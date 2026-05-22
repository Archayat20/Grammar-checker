from groq import Groq
from skill_loader import SkillLoader
import json


class GrammarChecker:
    def __init__(self, api_key: str, model: str):
        self.client = Groq(api_key=api_key)
        self.model = model
        self.skill = SkillLoader("skill.md").load()

    def _parse_response(self, raw: str) -> dict:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return json.loads(raw[start:end])

    def check(self, text: str, tone: str) -> dict:
        user_prompt = f"Tone: {tone}\n\nText:\n{text}"

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self.skill},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2,
            max_tokens=2000,
        )

        raw = response.choices[0].message.content.strip()
        return self._parse_response(raw)