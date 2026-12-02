"""Run one headless Claude Code turn and summarize what it did.

Usage: python run_turn.py --dir <workdir> --prompt-file <file> --log <out.jsonl> [--resume <session_id>]
Prints a JSON summary: session id, whether common-ground was invoked, tool calls, final text, cost.
"""
import argparse, json, os, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--dir", required=True)
ap.add_argument("--prompt-file", required=True)
ap.add_argument("--log", required=True)
ap.add_argument("--resume")
a = ap.parse_args()

prompt = open(a.prompt_file, encoding="utf-8").read()
exe = shutil.which("claude")
cmd = [exe, "-p", "--output-format", "stream-json", "--verbose", "--permission-mode", "acceptEdits"]
if a.resume:
    cmd += ["--resume", a.resume]
# Drop everything the desktop host injected so the child runs like a plain terminal session.
env = {k: v for k, v in os.environ.items()
       if not (k.startswith("CLAUDE") or k.startswith("ANTHROPIC"))}

p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                   cwd=a.dir, env=env, timeout=900)
with open(a.log, "w", encoding="utf-8") as f:
    f.write(p.stdout)

summary = {"session_id": None, "skill_calls": [], "tools": [], "denied": [], "final": None,
           "cost_usd": None, "returncode": p.returncode, "stderr": p.stderr[-500:] if p.stderr else ""}
for line in p.stdout.splitlines():
    try:
        ev = json.loads(line)
    except Exception:
        continue
    if ev.get("session_id"):
        summary["session_id"] = ev["session_id"]
    if ev.get("type") == "assistant":
        for c in ev.get("message", {}).get("content", []):
            if c.get("type") == "tool_use":
                name, inp = c.get("name"), c.get("input", {})
                if name == "Skill":
                    summary["skill_calls"].append(inp.get("skill") or inp.get("command") or inp)
                brief = inp.get("file_path") or inp.get("command") or inp.get("skill") or inp.get("pattern") or ""
                if name == "AskUserQuestion":
                    brief = [q.get("question") for q in inp.get("questions", [])]
                summary["tools"].append([name, str(brief)[:160]])
    if ev.get("type") == "user":
        for c in ev.get("message", {}).get("content", []) if isinstance(ev.get("message", {}).get("content"), list) else []:
            if c.get("type") == "tool_result" and c.get("is_error"):
                txt = c.get("content")
                summary["denied"].append(str(txt)[:160])
    if ev.get("type") == "result":
        summary["final"] = ev.get("result")
        summary["cost_usd"] = ev.get("total_cost_usd")

json.dump(summary, sys.stdout, ensure_ascii=False, indent=1)
