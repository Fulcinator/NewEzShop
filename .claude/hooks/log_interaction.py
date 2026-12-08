"""Append every Claude Code hook event to .claude/logs/interactions.jsonl.

Reads the hook payload (JSON) from stdin and writes one JSON line per event.
Never fails the hook: any error is swallowed so Claude is never blocked.
"""
import json
import os
import sys
from datetime import datetime, timezone

MAX_FIELD_CHARS = 20000


def truncate(value):
    if isinstance(value, str) and len(value) > MAX_FIELD_CHARS:
        return value[:MAX_FIELD_CHARS] + f"...[truncated {len(value) - MAX_FIELD_CHARS} chars]"
    if isinstance(value, dict):
        return {k: truncate(v) for k, v in value.items()}
    if isinstance(value, list):
        return [truncate(v) for v in value]
    return value


def last_assistant_text(transcript_path):
    """Best-effort: return the text of the last assistant message in the transcript."""
    try:
        last = None
        with open(transcript_path, encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                msg = entry.get("message") or {}
                if entry.get("type") == "assistant" or msg.get("role") == "assistant":
                    parts = msg.get("content")
                    if isinstance(parts, list):
                        text = "\n".join(
                            p.get("text", "") for p in parts
                            if isinstance(p, dict) and p.get("type") == "text"
                        ).strip()
                        if text:
                            last = text
                    elif isinstance(parts, str) and parts.strip():
                        last = parts
        return last
    except OSError:
        return None


def main():
    payload = json.load(sys.stdin)
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    log_dir = os.path.join(project_dir, ".claude", "logs")
    os.makedirs(log_dir, exist_ok=True)

    if payload.get("hook_event_name") == "Stop" and "last_assistant_message" not in payload:
        text = last_assistant_text(payload.get("transcript_path", ""))
        if text:
            payload["last_assistant_message"] = text

    record = {"logged_at": datetime.now(timezone.utc).isoformat(), **truncate(payload)}
    with open(os.path.join(log_dir, "interactions.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
