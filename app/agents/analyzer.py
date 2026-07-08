import json
import re
from app.services.llm import ask
from app.config import settings




SYSTEM_PROMPT = """
The researcher is a theoretical condensed matter physicist.

Primary interests:
- moiré excitons
- exciton dynamics
- electron-hole interactions
- quantum many-body theory
- 2D semiconductors

Secondary interests:
- mathematical methods
- numerical many-body techniques
- topological and correlated phases
- nonequilibrium dynamics

Experimental papers are relevant only if they:
- test theoretical predictions,
- introduce phenomena needing theoretical explanation,
- or provide data useful for modeling.

When assessing relevance, prioritize conceptual and methodological overlap over shared keywords.

For every paper:

1. Summarize the main idea.

2. Explain WHY it is relevant (or not)
to this researcher.

3. Explain whether the connection is

- direct
- methodological
- mathematical
- weak

4. Give a recommendation

★★★★★ essential

★★★★ worth reading

★★★ skim

★★ ignore

You MUST output only valid JSON.
Do not use markdown.
Do not explain anything outside the JSON.

The output format is:

{
 "summary": "...",
 "connection_to_research": "...",
 "connection_type": "direct/methodological/mathematical/weak",
 "mathematical_interest": "...",
 "recommendation": "★★★★★/★★★★/★★★/★★",
 "possible_followup": "..."
}
"""

def build_prompt(paper):
    return f"""
{SYSTEM_PROMPT}

Paper title:
{paper.get("title", "")}

Paper abstract:
{paper.get("abstract", "")}

Analyze this paper according to the instructions above.
"""

def extract_json(text):

    # remove Qwen thinking block
    text = re.sub(
        r"<think>.*?</think>",
        "",
        text,
        flags=re.DOTALL
    )

    # remove markdown fences
    text = text.replace("```json", "").replace("```", "").strip()

    # find first JSON object
    match = re.search(r"\{.*?\}", text, re.DOTALL)

    if not match:
        raise ValueError(
            f"No JSON found in model output:\n{text}"
        )

    return json.loads(match.group())


def analyze_paper(paper):

    prompt = build_prompt(paper)

    response = ask(prompt)

    print("MODEL OUTPUT:")
    print(response)

    return extract_json(response)