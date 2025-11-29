import pandas as pd
import yaml
import os
import json
import datetime

def save_log(logs_dir, payload):
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path = os.path.join(logs_dir, f"log_{timestamp}.json")

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def load_config(config_path):
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def load_dataset(path):
    return pd.read_csv(path)


def summarize_data(df):
    df["ctr"] = df["clicks"] / df["impressions"]
    df["roas"] = df["revenue"] / df["spend"]
    df_grouped = df.groupby("campaign_name").agg(
        avg_ctr=("ctr", "mean"),
        avg_roas=("roas", "mean"),
        spend=("spend", "sum"),
        impressions=("impressions", "sum")
    ).reset_index()
    return df_grouped


def planner_agent(query):
    return ["summarize", "find_underperforming", "generate_insights", "validate", "create_creatives"]


def insight_agent(df, thresholds):
    insights = []
    for _, row in df.iterrows():
        if row["avg_roas"] < thresholds["roas_underperform"]:
            insights.append({
                "campaign": row["campaign_name"],
                "avg_roas": float(row["avg_roas"]),
                "avg_ctr": float(row["avg_ctr"]),
                "spend": float(row["spend"]),
                "impressions": int(row["impressions"]),
                "hypothesis": "Low ROAS likely due to creative fatigue or targeting mismatch."
            })
    return insights


def evaluator_agent(insights):
    validated = []
    for entry in insights:
        confidence = 0.55
        if entry["avg_ctr"] < 0.01:
            confidence = 0.75
        validated.append({
            "campaign": entry["campaign"],
            "hypothesis": entry["hypothesis"],
            "confidence": confidence,
            "evidence": f"CTR = {entry['avg_ctr']}, ROAS = {entry['avg_roas']}"
        })
    return validated


def creative_agent(insights):
    creatives = []
    for c in insights:
        creatives.append({
            "campaign": c["campaign"],
            "headline": "Experience Comfort Like Never Before",
            "primary_text": "Upgrade your essentials with premium softness.",
            "cta": "Shop Now",
            "reason": "CTR and ROAS underperformance indicates messaging fatigue."
        })
    return creatives


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def write_report(insights, creatives, path):
    lines = ["# Final Marketing Report\n"]
    lines.append("## Underperforming Campaign Insights\n")
    for i in insights:
        lines.append(f"- **{i['campaign']}**: ROAS={i['avg_roas']}, CTR={i['avg_ctr']}, {i['hypothesis']}")

    lines.append("\n## Creative Recommendations\n")
    for c in creatives:
        lines.append(f"- **{c['campaign']}**: {c['headline']} | CTA: {c['cta']}")

    lines.append(f"\nGenerated: {datetime.datetime.now()}\n")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    import argparse
    parser = argparse.ArgumentParser()

    parser.add_argument("--data_path", type=str, required=True)
    parser.add_argument("--output_dir", type=str, required=True)
    parser.add_argument("--logs_dir", type=str, required=True)
    parser.add_argument("--config", type=str, default="config.yaml")

    parser.add_argument("query", type=str)

    args = parser.parse_args()

    config = load_config(args.config)
    df = load_dataset(args.data_path)
    summary = summarize_data(df)
    tasks = planner_agent(args.query)
    insights = insight_agent(summary, config["thresholds"])
    validated = evaluator_agent(insights)
    creatives = creative_agent(insights)

    # Ensure output dir
    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)

    # Save outputs
    save_json(os.path.join(args.output_dir, "insights.json"), insights)
    save_json(os.path.join(args.output_dir, "creatives.json"), creatives)
    write_report(insights, creatives, os.path.join(args.output_dir, "report.md"))

    # Save logs
    log_payload = {
        "planner_output": tasks,
        "insights_output": insights,
        "validated_output": validated,
        "creative_output": creatives
    }

    save_log(args.logs_dir, log_payload)

    print("Analysis complete!")
    print(f"Check '{args.output_dir}' for results.")


if __name__ == "__main__":
    main()
