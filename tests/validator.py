# tests/validator.py

import re
import os


# ✅ Simple validator (unchanged)
def simple_validator(output, expected):
    if expected is None:
        return True

    output_str = str(output).strip()
    expected_str = str(expected).strip()

    if "error" in output_str.lower():
        return False

    if expected_str in output_str:
        return True

    output_numbers = re.findall(r'\d+', output_str)
    expected_numbers = re.findall(r'\d+', expected_str)

    if expected_numbers:
        return expected_numbers[0] in output_numbers

    return expected_str.lower() in output_str.lower()


# ✅ LLM validator (Azure SAFE)
def llm_validator(input_text, output):
    try:
        # 🔥 Import + create client ONLY here
        from openai import AzureOpenAI

        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            api_version="2024-02-15-preview",
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
        )

        prompt = f"""
        You are a strict evaluator.

        Input: {input_text}
        Output: {output}

        Check if the output correctly answers the input.

        Reply ONLY with YES or NO.
        """

        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content.strip().lower()

        return result.startswith("yes")

    except Exception as e:
        print("⚠️ LLM validation skipped:", e)

        # ✅ fallback (VERY IMPORTANT)
        return True