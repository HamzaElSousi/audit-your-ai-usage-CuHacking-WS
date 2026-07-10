#!/usr/bin/env python3
"""
Workshop extraction template, Module 1.

Turns Claude Code session transcripts (~/.claude/projects/**/*.jsonl) into small,
structured digest files per project:
  <project>-user-messages.md   every genuine typed message, timestamped
  <project>-stats.json         per-session tool-call histograms, plan/error/
                                compaction counts, subagent + skill usage
  global-stats.json            the same, rolled up across all projects

Nothing here reads raw transcripts into an AI's context, this script's OUTPUT
is the only thing meant to be read by an analysis agent (see Module 2).

Usage:
    python3 extract_template.py [projects_root] [output_dir] [project_filter]

    projects_root   default: ~/.claude/projects
    output_dir      default: a fresh temp dir (path is printed at the end)
    project_filter  optional: only process project dirs containing this substring

Examples:
    python3 extract_template.py
    python3 extract_template.py ~/.claude/projects ./digests
    python3 extract_template.py ~/.claude/projects ./digests my-repo-name
"""
import json, os, re, sys, tempfile
from collections import Counter
from pathlib import Path


def parse_args():
    projects_root = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.home() / ".claude" / "projects"
    out = Path(sys.argv[2]).expanduser() if len(sys.argv) > 2 else Path(tempfile.mkdtemp(prefix="workshop-digests-"))
    proj_filter = sys.argv[3] if len(sys.argv) > 3 else None
    return projects_root, out, proj_filter


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def common_prefix(names):
    """Longest shared prefix across project dir names (usually the encoded home
    path Claude Code bakes into the directory name), stripped for readability.
    Generic by construction: no user/machine-specific string is hardcoded.
    Requires at least 2 names, with only one directory there's nothing to compare
    against, so stripping anything would just guess and mutilate the real name."""
    if len(names) < 2:
        return ""
    prefix = names[0]
    for n in names[1:]:
        while not n.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    if not prefix:
        return ""
    # only strip whole "-segment-" chunks, never leave a truncated word
    if prefix.endswith("-"):
        return prefix
    return prefix.rsplit("-", 1)[0] + "-" if "-" in prefix else ""


def main():
    projects_root, out, proj_filter = parse_args()
    if not projects_root.exists():
        print(f"No such directory: {projects_root}")
        print("If you're not using Claude Code, see workshop/07-appendix-other-tools.md instead.")
        sys.exit(1)

    out.mkdir(parents=True, exist_ok=True)
    all_dirs = sorted(p for p in projects_root.iterdir() if p.is_dir() and any(p.glob("*.jsonl")))
    if proj_filter:
        all_dirs = [p for p in all_dirs if proj_filter in p.name]
    if not all_dirs:
        print(f"No session files found under {projects_root}" + (f" matching '{proj_filter}'" if proj_filter else ""))
        print("Nothing to extract, use workshop/sample-data/example-session.jsonl instead.")
        sys.exit(0)

    prefix = common_prefix([p.name for p in all_dirs])
    global_stats = {}

    for pdir in all_dirs:
        files = sorted(pdir.glob("*.jsonl"))
        proj = pdir.name[len(prefix):] if prefix and pdir.name.startswith(prefix) else pdir.name
        proj = proj or pdir.name  # never let stripping produce an empty name
        msg_lines = [f"# User messages, {proj}\n"]
        sessions = []

        for f in files:
            sid = f.stem[:8]
            stats = dict(session=sid, first_ts=None, last_ts=None, typed_user_msgs=0,
                         assistant_msgs=0, sidechain_msgs=0, interruptions=0, tool_errors=0,
                         plan_mode_entries=0, compactions=0)
            tool_calls, subagents, skills, slash_cmds = Counter(), Counter(), Counter(), Counter()

            with open(f, encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    try:
                        rec = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    ts = rec.get("timestamp")
                    if ts:
                        if not stats["first_ts"] or ts < stats["first_ts"]:
                            stats["first_ts"] = ts
                        if not stats["last_ts"] or ts > stats["last_ts"]:
                            stats["last_ts"] = ts
                    rtype = rec.get("type")
                    if rec.get("isSidechain"):
                        stats["sidechain_msgs"] += 1
                    if rtype == "permission-mode" and rec.get("permissionMode") == "plan":
                        stats["plan_mode_entries"] += 1
                    if rec.get("isCompactSummary") or rtype == "summary" or rec.get("subtype") == "compact_boundary":
                        stats["compactions"] += 1

                    msg = rec.get("message") or {}
                    content = msg.get("content")

                    if rtype == "assistant" and not rec.get("isSidechain"):
                        stats["assistant_msgs"] += 1
                        if isinstance(content, list):
                            for b in content:
                                if isinstance(b, dict) and b.get("type") == "tool_use":
                                    name = b.get("name", "?")
                                    tool_calls[name] += 1
                                    inp = b.get("input") or {}
                                    if name in ("Task", "Agent"):
                                        subagents[inp.get("subagent_type") or "general"] += 1
                                    elif name == "Skill":
                                        skills[inp.get("skill") or inp.get("command") or "?"] += 1

                    elif rtype == "user":
                        txt = text_of(content)
                        if "[Request interrupted by user" in txt:
                            stats["interruptions"] += 1
                        if isinstance(content, list):
                            for b in content:
                                if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("is_error"):
                                    stats["tool_errors"] += 1
                        for m in re.findall(r"<command-name>([^<]+)</command-name>", txt):
                            slash_cmds[m.strip()] += 1
                        # genuine typed messages for the digest
                        if (not rec.get("isSidechain")
                                and rec.get("promptSource") in ("typed", None)
                                and txt.strip()
                                and not txt.startswith("<")
                                and not txt.startswith("[Request interrupted")
                                and "<system-reminder>" not in txt[:100]
                                and not (isinstance(content, list) and any(
                                    isinstance(b, dict) and b.get("type") == "tool_result" for b in content))):
                            stats["typed_user_msgs"] += 1
                            body = txt if len(txt) <= 2500 else txt[:2500] + f"\n...[truncated, {len(txt)} chars total]"
                            msg_lines.append(f"\n## [{ts or '?'}] session:{sid}\n{body}\n")

            stats["tool_calls"] = dict(tool_calls.most_common())
            stats["subagent_types"] = dict(subagents.most_common())
            stats["skills_invoked"] = dict(skills.most_common())
            stats["slash_commands"] = dict(slash_cmds.most_common())
            sessions.append(stats)

        (out / f"{proj}-user-messages.md").write_text("\n".join(msg_lines), encoding="utf-8")
        (out / f"{proj}-stats.json").write_text(json.dumps(sessions, indent=1), encoding="utf-8")

        roll = dict(sessions=len(sessions),
                    typed_user_msgs=sum(s["typed_user_msgs"] for s in sessions),
                    assistant_msgs=sum(s["assistant_msgs"] for s in sessions),
                    interruptions=sum(s["interruptions"] for s in sessions),
                    tool_errors=sum(s["tool_errors"] for s in sessions),
                    plan_mode_entries=sum(s["plan_mode_entries"] for s in sessions),
                    compactions=sum(s["compactions"] for s in sessions),
                    first=min((s["first_ts"] for s in sessions if s["first_ts"]), default=None),
                    last=max((s["last_ts"] for s in sessions if s["last_ts"]), default=None))
        tc, sa, sk, sc = Counter(), Counter(), Counter(), Counter()
        for s in sessions:
            tc.update(s["tool_calls"]); sa.update(s["subagent_types"]); sk.update(s["skills_invoked"]); sc.update(s["slash_commands"])
        roll["tool_calls"] = dict(tc.most_common())
        roll["subagent_types"] = dict(sa.most_common())
        roll["skills_invoked"] = dict(sk.most_common())
        roll["slash_commands"] = dict(sc.most_common())
        global_stats[proj] = roll
        print(f"OK {proj}: {roll['typed_user_msgs']} user msgs, {len(sessions)} sessions, {roll['interruptions']} interruptions")

    (out / "global-stats.json").write_text(json.dumps(global_stats, indent=1), encoding="utf-8")
    print("\nDigests written to", out)
    print("Next: Module 2, write a fan-out analysis prompt (templates/analysis-agent-prompt.md)")


if __name__ == "__main__":
    main()
