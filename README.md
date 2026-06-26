# AI Recruiter — Smarter Hiring Through Intelligence

Ranks candidates the way a great recruiter would — not by keywords, but by understanding who actually fits the role.

## Run it

```bash
python3 setup.py
```

That's it. The script generates data, scores all candidates, and saves results.

## How it works

5-signal scoring engine:

| Signal | Weight | What it measures |
|--------|--------|-----------------|
| Hard Requirements | 30% | 5 non-negotiable technical criteria |
| LLM Holistic | 20% | Claude judges the full candidate picture |
| Semantic Similarity | 20% | TF-IDF cosine vs JD text |
| Behavioral Signals | 15% | GitHub, Kaggle, OSS, publications |
| Career Trajectory | 15% | Progression quality & title-YOE fit |

## Outputs

- `output/ranked_candidates_full.json` — all 50 candidates ranked with scores
- `output/shortlist_top10.csv` — top 10 shortlist for recruiters

## Requirements

- Python 3.8+
- Anthropic API key (free at console.anthropic.com)
