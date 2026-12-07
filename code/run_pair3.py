
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from pypdf import PdfReader
from openai import OpenAI


# --------------------------------------------------
# 1. Load API key and connect to Groq
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY not found. Check your .env file."
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"


# --------------------------------------------------
# 2. Locate the two Pair 1 research papers
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PAPER_FOLDER = BASE_DIR.parent / "paper 3"

paper_a_path = PAPER_FOLDER / "Paper_A_Tsipras_2019.pdf"
paper_b_path = PAPER_FOLDER / "Paper_B_Raghunathan_2020.pdf"

OUTPUT_FOLDER = BASE_DIR / "outputs"
OUTPUT_FOLDER.mkdir(exist_ok=True)


# --------------------------------------------------
# 3. Extract text from PDF files
# --------------------------------------------------

def extract_pdf_text(pdf_path):
    if not pdf_path.exists():
        raise FileNotFoundError(
            f"Could not find PDF: {pdf_path}"
        )

    reader = PdfReader(str(pdf_path))

    pages_text = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages_text.append(text)

    full_text = "\n".join(pages_text)

    # Keep the input within a manageable size.
    return full_text[:8000]


print("Extracting text from Pair 1 PDFs...")

paper_a_text = extract_pdf_text(paper_a_path)
paper_b_text = extract_pdf_text(paper_b_path)

print("Paper A characters:", len(paper_a_text))
print("Paper B characters:", len(paper_b_text))


# --------------------------------------------------
# 4. Prepare identical paper input for both strategies
# --------------------------------------------------

paper_input = f"""
PAPER A:
{paper_a_text}

PAPER B:
{paper_b_text}
"""


# --------------------------------------------------
# 5. Define two prompting strategies
# --------------------------------------------------

prompt_strategy_1 = f"""
Compare the following two research papers.

Identify whether they make conflicting claims about
the same research question.

Return your answer as valid JSON with exactly these keys:
- conflicting_claim
- conflict_type
- explanation

The conflict_type must be one of:
contradictory_results
methodological_disagreement
replication_failure
definition_scope_mismatch
effect_size_disagreement
outdated_information

If there is no meaningful conflict, state that clearly.
Do not invent evidence.

The explanation must contain 2 to 4 sentences.

Research papers:
{paper_input}
"""


prompt_strategy_2 = f"""
You are an academic research assistant evaluating
potential scientific disagreements.

Analyse the two papers using these steps:

1. Identify the research question addressed by both papers.
2. Identify the main claim made by Paper A.
3. Identify the main claim made by Paper B.
4. Decide whether the claims genuinely disagree.
5. Select the most appropriate conflict category.

Important:
- Do not confuse different research topics with a conflict.
- Do not claim that one paper disproves the other unless
  the supplied text supports that conclusion.
- Distinguish disagreement about a method's effectiveness
  from disagreement about why it works.
- If the evidence is insufficient, say so.

Return ONLY valid JSON with these exact keys:
- conflicting_claim
- conflict_type
- explanation

Allowed conflict_type values:
contradictory_results
methodological_disagreement
replication_failure
definition_scope_mismatch
effect_size_disagreement
outdated_information

The explanation must contain 2 to 4 sentences.

Research papers:
{paper_input}
"""


# --------------------------------------------------
# 6. Run one prompting strategy
# --------------------------------------------------

def run_prompt(strategy_name, prompt):

    print(f"\nRunning {strategy_name}...")

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )
    answer = response.choices[0].message.content

    print(f"\n{strategy_name} result:")
    print(answer)

    # Save the raw response and prompt for reproducibility.
    result = {
        "pair_id": "ADV_003",
        "model": MODEL,
        "provider": "Groq",
        "strategy": strategy_name,
        "prompt": prompt,
        "raw_model_output": answer
    }

    output_path = OUTPUT_FOLDER / f"ADV_003_{strategy_name}.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print(f"Saved result to: {output_path}")


# --------------------------------------------------
# 7. Execute both strategies on the same paper input
# --------------------------------------------------

run_prompt("strategy_1", prompt_strategy_1)
run_prompt("strategy_2", prompt_strategy_2)

print("\nPair 3 experiments completed!")
