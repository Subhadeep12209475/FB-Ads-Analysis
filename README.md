Agentic Facebook Ads Performance Analyst

This project implements a multi-agent system that analyzes Facebook Ads performance, diagnoses ROAS drops, validates insights quantitatively, and generates new creative recommendations — fully aligned with the assignment requirements.

🚀 Quick Start
1. Activate Virtual Environment

Windows:

venv\Scripts\activate

2. Install Dependencies
pip install -r requirements.txt

3. Run the System

Using full dataset:

python src/run.py "Analyze ROAS drop" --data_path ./data/fb_ads.csv --output_dir ./reports --logs_dir ./logs --config ./config/config.yaml


If use_sample_data: true in config → system automatically uses:

data/sample_fb_ads.csv

📊 Project Overview

This agentic system automatically:

Diagnoses ROAS drop

Analyzes CTR, ROAS, Spend, Impressions

Creates hypotheses explaining performance

Validates reasons with quantitative metrics

Generates creative improvement ideas

🧠 Architecture
Agents Used:

Planner Agent
Breaks user query into tasks

Data Agent
Loads and summarizes dataset

Insight Agent
Generates hypotheses for ROAS changes

Evaluator Agent
Validates hypotheses using CTR, ROAS, thresholds

Creative Generator Agent
Produces new ad headlines + messages

Data Flow Diagram

(See full diagram in agent_graph.md)

⚙️ Config

config/config.yaml

seed: 42
use_sample_data: true
thresholds:
  low_ctr: 0.012
  roas_underperform: 1.0

Keys

seed: ensures reproducibility

use_sample_data:

true → use data/sample_fb_ads.csv

false → use full dataset

thresholds: evaluator rules

📁 Data Instructions
Main dataset

Place full data in:

data/fb_ads.csv

Sample dataset

Required by rubric (fast testing):

data/sample_fb_ads.csv


Use this when:

evaluators need quick run

reproducibility testing

debugging

🧪 Validation Logic (Evaluator)

The Evaluator checks:

1. ROAS underperformance
avg_roas < 1.0    (config threshold)

2. Low CTR
avg_ctr < 0.012   (config)

3. Confidence Scoring

More underperformance → higher confidence

High spend but low conversions → red flag

Cross-checked with impressions, clicks trend

4. Evidence

Each hypothesis includes:

avg CTR

avg ROAS

spend

impression volume

creative type

audience type

📄 Example Outputs
Example insights.json
[
  {
    "campaign": "Test Campaign A",
    "hypothesis": "ROAS drop likely due to creative fatigue or weak CTR.",
    "avg_roas": 0.82,
    "avg_ctr": 0.0095,
    "confidence": 0.72
  }
]

Example creatives.json
[
  {
    "campaign": "Test Campaign A",
    "headline": "Upgrade to Ultra-Soft Comfort",
    "primary_text": "New improved fabric designed for daily wear.",
    "cta": "Shop Now"
  }
]

Generated report (report.md) contains:

Summary

Diagnosed issues

Hypotheses

Validated insights

Creative recommendations

📦 Folder Structure
agentic-ads-analyst/
│ README.md
│ agent_graph.md
│ requirements.txt
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── fb_ads.csv
│   └── sample_fb_ads.csv
│
├── src/
│   ├── run.py
│   └── agents/
│       ├── planner.py
│       ├── data_agent.py
│       ├── insight_agent.py
│       ├── evaluator.py
│       ├── creative_generator.py
│       └── io_schemas.md
│
├── prompts/
│   ├── planner_prompt.txt
│   ├── insight_prompt.txt
│   ├── evaluator_prompt.txt
│   └── creative_prompt.txt
│
├── reports/
│   ├── report.md
│   ├── insights.json
│   └── creatives.json
│
├── logs/
│   └── log_*.json
│
└── tests/
    └── test_evaluator.py

🔁 Reproducibility

Seed fixed → deterministic behavior

Pinned versions → see requirements.txt

Sample dataset included → stable testing

Config switch → full/sample dataset behavior controlled

📈 Observability

All runs generate:

logs/log_YYYYMMDD_HHMMSS.json


This logs:

agent prompts

agent outputs

reasoning

evaluation decisions

timestamps
🧹 Git Hygiene

Your submission MUST include:

✔ At least 3 commits
✔ Release tag v1.0
✔ Pull Request named "self-review"
✔ Committed:

insights.json

creatives.json

report.md

logs/*.json

📝 Self-Review Template

Create a PR with this content:

### Self-Review: Design Choices

Architecture:
- Clear Planner → Data → Insight → Evaluator → Creative loop.
- Prompts stored externally for easy tuning.

Reproducibility:
- seed: 42 in config
- sample dataset included
- pinned dependencies

Observability:
- logs/*.json store prompt/response traces
- reports folder committed

Validation:
- Threshold-based evaluator
- Confidence scoring tied to ROAS & CTR drop

This PR finalizes v1.0 release.

🏁 Submission

You will submit:

GitHub Repo URL

Commit hash (run: git rev-parse HEAD)

Release tag: v1.0

Command used to generate outputs:

python src/run.py "Analyze ROAS drop" --data_path ./data/fb_ads.csv --output_dir ./reports --logs_dir ./logs --config ./config/config.yaml

