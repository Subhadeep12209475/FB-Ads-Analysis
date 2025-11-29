# Agent Input/Output Schemas

## Planner Agent
Input:
- user_query: string

Output:
- tasks: list of strings

---

## Data Agent
Input:
- data_path: string (path to CSV)

Output:
- dataframe: cleaned pandas DataFrame

---

## Insight Agent
Input:
- summarized dataframe
- thresholds from config

Output:
- list of insight dictionaries:
  - campaign
  - avg_roas
  - avg_ctr
  - hypothesis

---

## Evaluator Agent
Input:
- insights list

Output:
- validated list:
  - hypothesis
  - confidence score
  - evidence

---

## Creative Agent
Input:
- validated insights

Output:
- creatives.json structure:
  - headline
  - primary_text
  - CTA
  - rationale
