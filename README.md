# Detecting Scientific Conflicts with Prompting

## 1. Project Overview

This project investigates the ability of Large Language Models (LLMs) to detect scientific conflicts between research papers using different prompting strategies.

The objective is to identify papers that investigate related research questions but present different findings, conclusions, or explanations. The model-generated results are compared against manually prepared Gold Labels.

Three pairs of research papers from machine learning and related areas are used for the experiments.

## 2. Research Paper Pairs

| Pair ID | Research Domain | Paper A | Paper B |
|---|---|---|---|
| BN_001 | Batch Normalization | Ioffe & Szegedy (2015) | Santurkar et al. (2018) |
| ADAM_002 | Optimization Algorithms | Kingma & Ba (2014) | Reddi et al. (2018) |
| ADV_003 | Adversarial Machine Learning | Tsipras et al. (2019) | Raghunathan et al. (2020) |

The full bibliographic details and Gold Label JSON files are stored in the corresponding paper folders.

## 3. Methodology

The project follows these steps:

1. Select three pairs of research papers addressing related research questions.
2. Extract text from the PDF files using Python.
3. Prepare a Gold Label JSON file for each paper pair, including the conflicting claim, conflict type, supporting evidence, and explanation.
4. Apply two different prompting strategies to each paper pair using the same LLM.
5. Save the model-generated responses as JSON files.
6. Manually evaluate the generated responses against the Gold Labels.

The experiments use the Groq API with the `openai/gpt-oss-120b` model.

## 4. Evaluation

Each model output is evaluated using three criteria:

- **Conflict type correctness:** Whether the model identifies the correct category of conflict.
- **Conflicting claim correctness:** Whether the model correctly describes the disagreement between the papers.
- **Explanation quality:** A manual score from 1 to 5 based on the accuracy and clarity of the explanation.

The evaluation results for all three pairs and both prompting strategies are available in `code/evaluation_results.csv`.

## 5. Project Structure

```text
gen ai assignment/
│
├── README.md
│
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
    ├── .env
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

## 6. Requirements

- Python 3
- Groq API key
- Python packages listed in `code/requirements.txt`

## 7. Setup and Installation

### Step 1: Clone or download the repository

Open the project folder in Visual Studio