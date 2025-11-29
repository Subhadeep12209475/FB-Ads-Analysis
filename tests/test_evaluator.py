import sys
import os
import pandas as pd

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from run import insight_agent


def test_insight_agent_basic():
    df = pd.DataFrame({
        "campaign_name": ["A", "A", "B"],
        "avg_ctr": [0.01, 0.015, 0.02],
        "avg_roas": [0.5, 0.6, 1.2],
        "spend": [50, 60, 70],
        "impressions": [1000, 1500, 2000]
    })

    thresholds = {"roas_underperform": 1.0}

    insights = insight_agent(df, thresholds)

    assert isinstance(insights, list)
    assert len(insights) >= 1

    for item in insights:
        assert "campaign" in item
        assert "avg_roas" in item
        assert "hypothesis" in item
