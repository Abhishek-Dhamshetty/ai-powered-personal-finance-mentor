import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROK_API_KEY")


def generate_ai_advice(user_data, analysis, goals):

    if not API_KEY:
        return "⚠ API key missing. Check .env file."

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
You are a senior financial advisor with 25 years of real-world experience.

You must think like a human advisor guiding a client — not like a chatbot.

--------------------------------------------------
USER PROFILE:
{user_data}

FINANCIAL ANALYSIS:
{analysis}

USER GOALS:
{goals}
--------------------------------------------------

Your response must be structured EXACTLY like this:

🔍 1. Financial Diagnosis
- Explain user's condition clearly
- Mention strengths + weaknesses

🚨 2. Key Risks
- Identify top 2–3 risks
- Explain WHY they are dangerous

❌ 3. Mistakes
- Highlight poor financial decisions
- Keep it simple and direct

🎯 4. Goal Feasibility
- Are goals realistic?
- Which goals are at risk?

📊 5. Optimized Strategy
- How should user allocate money
- What should be prioritized first

🪜 6. Step-by-Step Action Plan
- Give clear steps (monthly ₹ based)

⚖️ 7. Decision Comparison (VERY IMPORTANT)
- If user follows plan → what happens
- If user ignores plan → what happens

🏁 8. FINAL VERDICT (VERY STRONG)
- One clear line:
  "Proceed" or "Do NOT proceed"

--------------------------------------------------

IMPORTANT RULES:
- Use ₹ amounts wherever possible
- Be practical, not theoretical
- Speak like a real advisor
- Be slightly strict if user is making mistakes
- Keep it structured and readable
"""

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        print("API RESPONSE:", result)

        if "choices" in result:
            return result["choices"][0]["message"]["content"]

        elif "error" in result:
            return f"⚠ API Error: {result['error']['message']}"

        else:
            return f"⚠ Unexpected response: {result}"

    except Exception as e:
        return f"⚠ Exception: {str(e)}"