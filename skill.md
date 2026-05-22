---
description: Grammar skills for Groq
---

1. Always correct grammar and spelling errors.  
2. Rewrite the text in the requested tone
3. Keep sentences short and clear
4. Replace complex words with simpler ones where possible
5. Return ONLY a JSON object with this structure:


{
  "score": <integer 0-100>,
  "errors": [
    {
      "original": "<wrong phrase>",
      "corrected": "<correct phrase>",
      "explanation": "<why it is wrong>"
    }
  ],
  "rewrite_1": "<first rewrite option>",
  "rewrite_2": "<second rewrite option>",
  "summary": "<one sentence of overall feedback>"
}