# tests/test_runner.py

import requests
from test_cases import test_cases
from validator import simple_validator  # use only simple for now

API_URL = "http://localhost:8000/run-agent"


def run_tests():
    results = []
    passed_count = 0

    print("\n🚀 Running Agent Tests...\n")

    for test in test_cases:
        print(f"👉 Testing: {test['name']}")

        try:
            response = requests.post(
                API_URL,
                json={"input": test["input"]}
            )

            print("Status Code:", response.status_code)

            # ✅ Safe JSON parsing
            try:
                data = response.json()
            except Exception:
                print("❌ Invalid JSON response:", response.text)
                data = {"error": response.text}

            # ✅ Extract output safely
            output = data.get("response") or data.get("error")

            # 🔍 Debug (per test — IMPORTANT)
            print("Expected:", test["expected"])
            print("Output:", output)

            # ✅ Validation
            passed = simple_validator(output, test["expected"])

            if passed:
                print("✅ PASS\n")
                passed_count += 1
            else:
                print("❌ FAIL\n")

            results.append({
                "name": test["name"],
                "input": test["input"],
                "output": output,
                "passed": passed
            })

        except Exception as e:
            print("❌ ERROR:", e)
            results.append({
                "name": test["name"],
                "error": str(e),
                "passed": False
            })

    total = len(test_cases)

    print("📊 SUMMARY")
    print(f"Passed: {passed_count}/{total}")
    print(f"Accuracy: {(passed_count/total)*100:.2f}%")

    return results


if __name__ == "__main__":
    run_tests()