"""Recompute a council benchmark from one iteration. Write JSON to stdout."""
import json
import re
import sys
from pathlib import Path
from statistics import mean


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def component(name):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
        raise ValueError(f"Invalid directory name: {name!r}")
    return name


def verified(result):
    evidence = result.get("evidence")
    return (type(result.get("passed")) is bool
            and isinstance(evidence, str) and bool(evidence.strip()))


def tally(folder, assertions, mechanical, coverage, disagreements):
    path = folder / "grading.json"
    if not any(f.is_file() for f in (folder / "outputs").rglob("*")):
        return {"status": "missing_output"}
    for grader in coverage.values():
        grader["expected"] += len(assertions) - len(mechanical)
    if not path.is_file():
        return {"status": "missing_grade"}
    results = read(path)["assertion_results"]
    if [r["text"] for r in results] != assertions:
        raise ValueError(f"Assertions differ from the frozen case in {path}")
    passed = splits = 0
    ungraded = []
    for number, result in enumerate(results, 1):
        votes = result.get("votes", {})
        if number in mechanical:
            if votes:
                raise ValueError(f"Mechanical check has votes in {path}")
            if not verified(result):
                ungraded.append(number)
                continue
            outcome = result["passed"]
        else:
            yes = no = 0
            for grader, vote in votes.items():
                if grader not in coverage:
                    raise ValueError(f"Unexpected grader {grader} in {path}")
                if verified(vote):
                    coverage[grader]["valid"] += 1
                    yes += vote["passed"]
                    no += not vote["passed"]
            splits += int(yes > 0 and no > 0)
            if yes and no:
                disagreements.append({"run": "/".join(folder.parts[-3:]), "assertion": number,
                                      "pass_votes": yes, "fail_votes": no})
            if yes == no:
                if result.get("passed") is not None:
                    raise ValueError(f"Unresolved assertion {number} in {path} must have a null verdict")
                ungraded.append(number)
                continue
            outcome = yes > no
            if result.get("passed") is not outcome:
                raise ValueError(f"Verdict differs from votes in {path}, assertion {number}")
        passed += outcome
    if ungraded:
        return {"status": "ungraded", "assertions": ungraded}
    timing = folder / "timing.json"
    usage = read(timing) if timing.is_file() else {}
    for metric in ("duration_ms", "total_tokens"):
        value = usage.get(metric)
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f"Invalid {metric} in {timing}")
    return {"status": "graded", "passed": passed, "total": len(results), "splits": splits,
            "time_seconds": usage["duration_ms"] / 1000 if usage.get("duration_ms") is not None else None,
            "tokens": usage.get("total_tokens")}


def summarize(pairs, modes):
    summary = {mode: {} for mode in modes}
    for mode in modes:
        rows = [pair[mode] for pair in pairs.values()]
        total = sum(row["total"] for row in rows)
        passed = sum(row["passed"] for row in rows)
        summary[mode].update(passed=passed, total=total,
                             split_decisions=sum(row["splits"] for row in rows),
                             pass_rate={"mean": passed / total if total else None, "stddev": None})
    for metric in ("time_seconds", "tokens"):
        both = [pair for pair in pairs.values() if all(pair[m][metric] is not None for m in modes)]
        for mode in modes:
            value = mean(p[mode][metric] for p in both) if both else None
            summary[mode][metric] = {"mean": value, "stddev": None, "pairs": len(both)}
    summary["delta"] = {}
    for metric in ("pass_rate", "time_seconds", "tokens"):
        a, b = (summary[mode][metric]["mean"] for mode in modes)
        summary["delta"][metric] = a - b if a is not None and b is not None else None
    return summary


def aggregate(root):
    plan = read(root / "council.json")
    models = plan["models"]
    modes = ["with_skill", plan["baseline"]]
    if modes[1] not in ("without_skill", "old_skill") or not models or len(set(models)) != len(models):
        raise ValueError("Expected distinct delegates and a valid baseline")
    cases = read(root / "evals.json")["evals"]
    by_id = {c["id"]: c["assertions"] for c in cases}
    if (not cases or len(by_id) != len(cases) or len(plan["cases"]) != len(cases)
            or set(plan["cases"].values()) != set(by_id)
            or not set(plan.get("mechanical", {})).issubset(plan["cases"])):
        raise ValueError("Expected one directory per frozen test case")
    coverage = {model: {"expected": 0, "valid": 0} for model in models}
    reports = {}
    disagreements = []
    for model in models:
        paired, missing = {}, {}
        for slug, case_id in plan["cases"].items():
            assertions = by_id[case_id]
            mechanical = set(plan.get("mechanical", {}).get(slug, []))
            if not assertions or not mechanical.issubset(range(1, len(assertions) + 1)):
                raise ValueError(f"Invalid assertion list or mechanical check index for {slug}")
            parent = root / ("eval-" + component(slug)) / component(model)
            pair = {mode: tally(parent / mode, assertions, mechanical, coverage, disagreements)
                    for mode in modes}
            if all(row["status"] == "graded" for row in pair.values()):
                paired[slug] = pair
            else:
                missing[slug] = pair
        reports[model] = {"completed_pairs": len(paired), "missing_pairs": missing,
                          "run_summary": summarize(paired, modes), "cases": paired}
    for counts in coverage.values():
        counts["unavailable"] = counts["expected"] - counts["valid"]
    totals = {mode: {key: sum(report["run_summary"][mode][key] for report in reports.values())
                     for key in ("passed", "total", "split_decisions")} for mode in modes}
    return {"planned_answers": len(models) * len(cases) * len(modes), "totals": totals,
            "models": reports, "grade_coverage": coverage, "disagreements": disagreements,
            "completed_pairs": sum(r["completed_pairs"] for r in reports.values()),
            "total_votes": sum(c["valid"] for c in coverage.values())}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 aggregate_council.py ITERATION")
    print(json.dumps(aggregate(Path(sys.argv[1])), indent=2, allow_nan=False))
