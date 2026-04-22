import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

VALID_LABELS = ["bug", "feature", "question", "documentation", "performance", "security"]

def classify_issue(title, body):
    prompt = f"""You are a GitHub issue classifier. Analyze the issue below and return ONLY one label from this exact list:
bug, feature, question, documentation, performance, security

Rules:
- bug: something is broken or not working
- feature: request for new functionality
- question: asking for help or clarification
- documentation: related to docs or readme
- performance: speed or memory related
- security: vulnerability or security concern

Return ONLY the single word label. Nothing else. No explanation.

Issue Title: {title}
Issue Body: {body}

Label:"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=10,
            temperature=0
        )
        
        label = response.choices[0].message.content.strip().lower()
        
        if label not in VALID_LABELS:
            print(f"Unexpected label '{label}' — using fallback 'question'")
            return "question"
        
        return label

    except Exception as e:
        print(f"Groq API error: {e}")
        return "question"


if __name__ == "__main__":
    title = "Login button not working on mobile"
    body = "When I click the login button on mobile devices, nothing happens. The page doesn't redirect."
    
    print(f"Classifying issue: '{title}'")
    label = classify_issue(title, body)
    print(f"Predicted label: {label}")