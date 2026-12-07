# Detecting Scientific Conflicts with Prompting

## 1. Project Overview

This project investigates the ability of Large Language Models (LLMs) to detect scientific conflicts between research papers using different prompting strategies.

The objective is to identify papers that investigate related research questions but present different findings, conclusions, or explanations. Model-generated results are compared against manually prepared Gold Labels.

Three pairs of research papers from machine learning and related areas are used in the experiments.

## 2. Research Paper Pairs

| Pair ID | Research Domain | Paper A | Paper B |
|---|---|---|---|
| BN_001 | Batch Normalization | Ioffe & Szegedy (2015) | Santurkar et al. (2018) |
| ADAM_002 | Optimization Algorithms | Kingma & Ba (2014) | Reddi et al. (2018) |
| ADV_003 | Adversarial Machine Learning | Tsipras et al. (2019) | Raghunathan et al. (2020) |

The research paper PDFs and corresponding Gold Label JSON files are stored in their respective folders.

## 3. Methodology

The project follows these steps:

1. Select three pairs of research papers addressing related research questions.
2. Extract text from PDF files using Python and PyPDF.
3. Prepare one Gold Label JSON file for each pair, containing bibliographic details, the conflicting claim, conflict type, supporting evidence and explanation.
4. Apply two prompting strategies to each pair using the same LLM and identical paper text.
5. Save model-generated responses as JSON files.
6. Manually evaluate the generated responses against the Gold Labels.

### Prompting Strategies

- **Strategy 1 – Direct Comparison:** The model directly compares both papers and identifies whether their claims conflict.
- **Strategy 2 – Structured Analysis:** The model identifies the shared research question, extracts the main claim of each paper, and determines whether the claims genuinely disagree.

Both strategies request JSON containing `conflicting_claim`, `conflict_type`, and `explanation`. Six conflict categories are used.

## 4. Model and Experimental Setup

- **API Provider:** Groq
- **Model:** `openai/gpt-oss-120b`
- **Temperature:** 0
- **Input:** Extracted PDF text (first 8,000 characters per paper)
- **Number of paper pairs:** 3
- **Prompting strategies:** 2
- **Total model outputs:** 6

Both prompting strategies receive the same paper text to ensure a consistent comparison.

## 5. Evaluation

Each model output is evaluated using three criteria:

- **Conflict type correctness:** Whether the model identifies the correct conflict category.
- **Conflicting claim correctness:** Whether the model correctly describes the disagreement.
- **Explanation quality:** A manual score from 1 to 5 based on accuracy and clarity.

The results are stored in `code/evaluation_results.csv`.

| Evaluation | Strategy 1 | Strategy 2 |
|---|---:|---:|
| Conflict type accuracy | 2/3 | 3/3 |
| Average explanation score | 3.00/5 | 4.33/5 |
| Fully correct conflicting claims | 0/3 | 2/3 |

Strategy 2 performed better in this experiment, although the results are based on only three paper pairs.

## 6. Project Structure

```text
gen ai assignment/
│
├── README.md
├── paper1/
│   ├── BN_001_gold.json
│   ├── Paper_A_Ioffe_2015.pdf
│   └── Paper_B_Santurkar_2018.pdf
│
├── paper 2/
│   ├── ADAM_002_gold.json
│   ├── Paper_A_Kingma_2014.pdf
│   └── Paper_B_Reddi_2018.pdf
│
├── paper 3/
│   ├── ADV_003_gold.json
│   ├── Paper_A_Tsipras_2019.pdf
│   └── Paper_B_Raghunathan_2020.pdf
│
└── code/
    ├── .gitignore
    ├── requirements.txt
    ├── test_api.py
    ├── run_experiments.py
    ├── run_pair2.py
    ├── run_pair3.py
    ├── evaluation_results.csv
    └── outputs/
        ├── BN_001_strategy_1.json
        ├── BN_001_strategy_2.json
        ├── ADAM_002_strategy_1.json
        ├── ADAM_002_strategy_2.json
        ├── ADV_003_strategy_1.json
        └── ADV_003_strategy_2.json
```

## 7. Requirements

- Python 3
- Groq API key
- Packages listed in `code/requirements.txt`

## 8. Setup and Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/VarshithaRavi198/scientific-conflict-detection.git
cd scientific-conflict-detection
```

### Step 2: Create and activate a virtual environment

```bash
cd code
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the API key

Create a `.env` file inside the `code` folder and add:

```text
OPENAI_API_KEY=your_groq_api_key
```

The API key is loaded through `python-dotenv`. The `.env` file must not be uploaded to GitHub.

## 9. Running the Experiments

Run the following commands from inside the `code` folder:

```bash
python run_experiments.py
python run_pair2.py
python run_pair3.py
```

The scripts extract the paper text, call the Groq API using both prompting strategies, and save the generated JSON responses in the `code/outputs/` folder.

The evaluation results are maintained separately in `code/evaluation_results.csv`.

**Note:** Running the experiments requires a valid Groq API key and API availability. The previously generated outputs are included in the repository.

## 10. Limitations

- Only three research paper pairs were evaluated.
- Only one LLM was used.
- The model received only the first 8,000 characters of each paper.
- Some model responses did not follow the required JSON structure or overstated the papers' conclusions.
- Evaluation of explanation quality was performed manually.

## 11. AI Assistance

AI assistance was used for Python implementation, debugging, and documentation. Gold Labels and model evaluation results were manually reviewed.

## 12. Repository

GitHub: https://github.com/VarshithaRavi198/scientific-conflict-detection