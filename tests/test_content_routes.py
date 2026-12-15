"""Static contract tests for skill discovery (not an LLM route evaluator)."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_discovery_metadata_does_not_claim_ambiguous_deliverables():
    header = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    description = next(line.split(": ", 1)[1] for line in header.splitlines()
                       if line.startswith("description: "))
    assert json.loads(description) == json.loads(
        (ROOT / "skill.json").read_text(encoding="utf-8"))["description"]
    triggers = {line[4:] for line in header.splitlines() if line.startswith("  - ")}
    assert {"论文阅读笔记", "产品选型综述报告", "分镜"} <= triggers
    assert not (triggers & {"文献综述", "文生视频", "AI视频生成", "text-to-video"})


def test_negative_examples_do_not_reenter_via_literal_triggers():
    header = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
    triggers = {line[4:] for line in header.splitlines() if line.startswith("  - ")}
    cases = json.loads((ROOT / "triggers/trigger-queries.json").read_text(encoding="utf-8"))
    for case in cases["queries"]:
        if case["expect"] == "no" and case["owner"] in {"none", "liuxiang", "lizhu"}:
            # Negative imperatives such as "不要总结" are not positive intent.
            request = case["q"].replace("不要总结", "")
            assert not {word for word in triggers if word in request}, case["q"]
