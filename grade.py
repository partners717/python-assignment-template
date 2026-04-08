import subprocess
import json
import re


def run_tests():
    result = subprocess.run(
        ["pytest", "tests/test_calculator.py", "-v"],
        capture_output=True,
        text=True
    )

    output = result.stdout + "\n" + result.stderr
    print(output)

    passed_match = re.search(r"(\d+)\s+passed", output)
    failed_match = re.search(r"(\d+)\s+failed", output)

    passed = int(passed_match.group(1)) if passed_match else 0
    failed = int(failed_match.group(1)) if failed_match else 0
    total = passed + failed

    if total == 0:
        score = 0
    else:
        score = int((passed / total) * 100)

    status = "PASS" if failed == 0 and total > 0 else "FAIL"

    report = {
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "score": score,
        "status": status
    }

    with open("grade_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\nFinal Grade Report")
    print(json.dumps(report, indent=4))

    return result.returncode


if __name__ == "__main__":
    exit_code = run_tests()
    raise SystemExit(exit_code)
