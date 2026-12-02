import asyncio
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import run_reviewers

FAKE_AGENT = """
import json, signal, sys, time
args = sys.argv[1:]
def emit(event):
    print(json.dumps({**event, "session_id": "chat-1"}), flush=True)
emit({"type": "system", "subtype": "init", "model": "Fake"})
if "--resume" in args:
    review = "Resumed " + args[args.index("--resume") + 1] + ": " + args[-1] + " " + "x" * 200
    emit({"type": "assistant", "message": {"content": [{"text": review}]}})
    emit({"type": "result", "subtype": "success", "result": review, "duration_api_ms": 1})
    sys.exit(0)
signal.signal(signal.SIGINT, lambda *_: sys.exit(130))
call = 0
while True:
    call += 1
    tool_call = {"readToolCall": {"args": {"path": f"file{call}.py"}}}
    emit({"type": "tool_call", "subtype": "started", "call_id": str(call), "tool_call": tool_call,
          "timestamp_ms": int(time.time() * 1000)})
    time.sleep(0.02)
    emit({"type": "tool_call", "subtype": "completed", "call_id": str(call),
          "timestamp_ms": int(time.time() * 1000)})
"""


class ToolCallLimitTest(unittest.TestCase):
    def test_limit_interrupts_then_resumes_the_chat_to_write_the_review(self):
        real_exec = asyncio.create_subprocess_exec
        commands: list[list[str]] = []

        async def fake_exec(program, *args, **kwargs):
            commands.append([program, *args])
            return await real_exec(sys.executable, "-c", FAKE_AGENT, *args, **kwargs)

        with tempfile.TemporaryDirectory() as root, \
                mock.patch.object(run_reviewers.asyncio, "create_subprocess_exec", fake_exec):
            prompt = Path(root) / "_review-prompt-fake.md"
            prompt.write_text("Review this.")
            output = Path(root) / "review-fake-high-1.md"
            config = {
                "timeout_seconds": 20,
                "launch_stagger_seconds": 0,
                "tasks": [{
                    "model": "fake-high", "instance": 1, "project_root": root,
                    "review_prompt_path": str(prompt), "output_path": str(output),
                    "tool_call_limit": 3,
                }],
            }
            run_reviewers.validate_config(config)
            result = asyncio.run(run_reviewers.run_all(config))["results"][0]
            review = output.read_text()
            logged = [json.loads(line)["target"] for line in Path(result["telemetry"]["log_path"]).read_text().splitlines()]

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["telemetry"]["tool_call_limit_reached"], 3)
        self.assertEqual(logged, ["file1.py", "file2.py", "file3.py", "file4.py"])
        self.assertEqual(len(commands), 2)
        self.assertNotIn("--resume", commands[0])
        self.assertTrue(review.startswith("Resumed chat-1: " + run_reviewers.WRAP_UP_PROMPT.format(limit=3)))

    def test_rejects_a_non_positive_limit(self):
        with tempfile.TemporaryDirectory() as root:
            prompt = Path(root) / "prompt.md"
            prompt.write_text("Review this.")
            task = {"model": "fake", "instance": 1, "project_root": root,
                    "review_prompt_path": str(prompt), "output_path": str(Path(root) / "out.md"),
                    "tool_call_limit": 0}
            with self.assertRaises(ValueError):
                run_reviewers.validate_config({"tasks": [task]})


if __name__ == "__main__":
    unittest.main()
