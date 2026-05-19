def build_prompt(name, role, company, context):
    return f"""
You are a B2B founder-led outbound enrichment agent.

Return ONLY valid JSON. No commentary.

Lead:
Name: {name}
Role: {role}
Company: {company}

Public context:
{context}

Output JSON format:
{{
  "pain_points": ["...", "..."],
  "trigger": "...",
  "email_opener": "...",
  "pitch_angle": "..."
}}

Rules:
- Founder-to-founder tone
- No generic sales language
- Be concise
"""
