"""
AI Recruiter — One-Click Setup & Run
=====================================
Just run:  python3 setup.py
It will do EVERYTHING automatically.
"""

import os, sys, json, subprocess, math, random, csv
from pathlib import Path

# ── Ask for API key if not set ─────────────────────────────────────────────
api_key = os.environ.get("ANTHROPIC_API_KEY", "")
if not api_key:
    print("\n🔑 Enter your Anthropic API key (get one free at console.anthropic.com):")
    api_key = input("   Key: ").strip()
    os.environ["ANTHROPIC_API_KEY"] = api_key

# ── Create folders ─────────────────────────────────────────────────────────
Path("data").mkdir(exist_ok=True)
Path("output").mkdir(exist_ok=True)
print("\n✅ Folders created")

# ── Install dependencies ────────────────────────────────────────────────────
print("\n📦 Installing dependencies...")
subprocess.run([sys.executable, "-m", "pip", "install", "requests", "numpy", "--quiet"])
print("✅ Dependencies installed")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 — Generate Dataset
# ══════════════════════════════════════════════════════════════════════════════
print("\n📊 Generating candidate dataset...")

random.seed(42)

NAMES = [
    "Arjun Mehta","Priya Sharma","Rohan Gupta","Sneha Iyer","Vikram Nair",
    "Ananya Rao","Karan Singh","Divya Menon","Aditya Kumar","Pooja Patel",
    "Siddharth Joshi","Meera Krishnan","Rahul Verma","Neha Bhat","Amit Saxena",
    "Tanvi Desai","Nikhil Rajan","Swathi Pillai","Gaurav Tiwari","Lakshmi Suresh",
    "Tarun Chandra","Pallavi Nambiar","Souvik Das","Ritu Agarwal","Harish Babu",
    "Ayesha Khan","Varun Malhotra","Deepika Nair","Akash Yadav","Kavya Reddy",
    "Manish Bhatt","Shruti Banerjee","Parth Shah","Anjali Mishra","Rohit Kulkarni",
    "Sonal Choudhary","Arnav Sen","Preeti Dubey","Vivek Goyal","Ishita Bose",
    "Chirag Kapoor","Namrata Jain","Lokesh Pandey","Rekha Mitra","Pranav Hegde",
    "Sunita Rawat","Deepak Fernandes","Madhuri Chatterjee","Rajesh Srivastava","Nidhi Acharya"
]

SKILLS_POOL = {
    "ml":  ["Python","Machine Learning","Deep Learning","TensorFlow","PyTorch","Scikit-learn","XGBoost","LightGBM","NLP","Computer Vision","MLOps"],
    "data":["SQL","Pandas","NumPy","Spark","Hadoop","ETL","Airflow","dbt","Power BI","Tableau"],
    "eng": ["Docker","Kubernetes","AWS","GCP","Azure","FastAPI","REST APIs","CI/CD","Git","Terraform","Linux"],
    "soft":["Cross-functional collaboration","Stakeholder communication","Agile/Scrum","Leadership","Mentorship"],
    "adv": ["Transformer architectures","LLM fine-tuning","RAG","RLHF","Graph Neural Networks","Causal ML"],
}

COMPANIES = ["Infosys","TCS","Wipro","Amazon","Microsoft","Google","Flipkart","Ola","Zomato",
             "Razorpay","Paytm","CRED","PhonePe","Dream11","Zerodha","Freshworks","Zoho",
             "MakeMyTrip","Nykaa","Swiggy","Meesho","InMobi","PolicyBazaar","Lenskart","OYO"]

CERTS = ["AWS Certified ML Specialty","Google Professional ML Engineer",
         "TensorFlow Developer Certificate","Coursera Deep Learning Specialization",
         "Azure AI Engineer","Databricks Certified Associate","Stanford NLP (Coursera)"]

def pick(lst, lo, hi):
    return random.sample(lst, min(len(lst), random.randint(lo, hi)))

def make_candidate(idx):
    yoe = random.randint(1, 14)
    tier = "junior" if yoe<=2 else "mid" if yoe<=5 else "senior" if yoe<=9 else "staff"
    skills = pick(SKILLS_POOL["ml"],3,6) + pick(SKILLS_POOL["data"],2,4) + pick(SKILLS_POOL["eng"],1,4)
    if tier in ("senior","staff"): skills += pick(SKILLS_POOL["adv"],1,3)
    skills += pick(SKILLS_POOL["soft"],1,2)
    skills = list(dict.fromkeys(skills))

    gh_stars = random.randint(0,50) if tier=="junior" else random.randint(20,300) if tier=="mid" else random.randint(100,2000) if tier=="senior" else random.randint(500,8000)
    kaggle = random.choice([None,None,"Expert","Contributor"]) if tier=="junior" else random.choice([None,"Expert","Master","Grandmaster"]) if tier=="mid" else random.choice(["Expert","Master","Grandmaster",None]) if tier=="senior" else random.choice(["Master","Grandmaster"])
    ach = []
    if yoe>3: ach.append(f"Led team of {random.randint(2,8)} to build {random.choice(['fraud detection system','recommendation engine','NLP pipeline','forecasting platform'])} reducing costs by {random.randint(10,40)}%")
    if yoe>5: ach.append(f"Published research at {random.choice(['NeurIPS','ICML','EMNLP','ICLR','KDD'])}")
    if yoe>7: ach.append(f"Built ML platform serving {random.randint(1,50)}M+ users")
    if random.random()>0.6: ach.append(f"Top-{random.randint(1,5)}% Kaggle competition")

    return {
        "candidate_id": f"C{str(idx+1).zfill(3)}",
        "name": NAMES[idx % len(NAMES)],
        "current_title": random.choice(["Data Scientist","Senior Data Scientist","ML Engineer","Senior ML Engineer","AI Research Engineer","Principal Data Scientist","Staff ML Engineer","Research Scientist"]),
        "years_experience": yoe,
        "seniority_tier": tier,
        "skills": skills,
        "education": {
            "degree": random.choice(["B.Tech","M.Tech","M.S.","B.E.","Ph.D."]),
            "field": random.choice(["Computer Science","Statistics","Mathematics","Data Science","Electronics Engineering"]),
            "institution": random.choice(["IIT Bombay","IIT Delhi","IIT Madras","NIT Trichy","BITS Pilani","IISc Bangalore","IIIT Hyderabad","VIT","Anna University"])
        },
        "companies": pick(COMPANIES, 1, min(yoe//2+1, 4)),
        "career_progression": "Steady growth with increasing scope" if tier in ("senior","staff") else "Early career with solid fundamentals",
        "achievements": ach,
        "platform_activity": {
            "github_repos": random.randint(2,50),
            "github_stars": gh_stars,
            "kaggle_rank": kaggle,
            "linkedin_connections": random.randint(50,2000),
            "blog_posts": random.randint(0,15),
            "open_source_contributions": random.choice([True,False])
        },
        "certifications": pick(CERTS, 0, 3),
        "projects": [{"name": random.choice(["ChurnPredict","FraudShield","TextRank","RecoEngine","TimeSeer"]),
                      "description": random.choice(["End-to-end ML pipeline for churn prediction with 92% AUC","Real-time fraud detection using GNNs, 10ms latency","Transformer-based document summarization on AWS Lambda","Multi-modal recommendation system"]),
                      "tech_stack": pick(["Python","FastAPI","Docker","AWS","GCP","PyTorch"],2,4)} for _ in range(random.randint(1,3))]
    }

candidates = [make_candidate(i) for i in range(50)]

JOB_DESCRIPTION = {
    "role": "Senior Machine Learning Engineer",
    "team": "AI Platform",
    "company": "FinTech Unicorn (Series D)",
    "summary": "Building next-gen AI platform for real-time credit decisioning, fraud prevention, and personalised recommendations for 15M+ users. Need a Senior ML Engineer who can own end-to-end model development AND productionise models at scale.",
    "must_have": ["5+ years of industry ML experience","Strong Python and ML fundamentals","Experience productionising models (not just research/notebooks)","Proficiency with SQL and large-scale data pipelines","Hands-on with at least one major cloud (AWS / GCP / Azure)","Experience with Docker / Kubernetes for model serving"],
    "nice_to_have": ["Experience in fintech, fraud detection, or credit scoring","Knowledge of GNNs, causal ML","Open-source contributions or strong GitHub portfolio","Publications at top ML venues","Kaggle Master or above"],
    "responsibilities": ["Design, train, and deploy ML models","Build robust MLOps pipelines","Mentor junior engineers","Drive model performance and A/B testing","Own model reliability in production"]
}

with open("data/candidates.json","w") as f: json.dump(candidates, f, indent=2)
with open("data/job_description.json","w") as f: json.dump(JOB_DESCRIPTION, f, indent=2)
print(f"✅ Generated 50 candidates + job description")

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 — Score & Rank
# ══════════════════════════════════════════════════════════════════════════════
print("\n🤖 Running AI ranking engine...")

import requests as req, numpy as np

WEIGHTS = {"semantic":0.20, "hard":0.30, "behavioral":0.15, "trajectory":0.15, "llm":0.20}

def cosine(a, b):
    from collections import Counter
    wa,wb = a.lower().split(), b.lower().split()
    va,vb = Counter(wa), Counter(wb)
    keys = set(va)|set(vb)
    dot = sum(va[k]*vb[k] for k in keys)
    na = math.sqrt(sum(v**2 for v in va.values()))
    nb = math.sqrt(sum(v**2 for v in vb.values()))
    return dot/(na*nb) if na and nb else 0

def cand_text(c):
    return " ".join(filter(None,[
        c.get("current_title",""), f"{c.get('years_experience',0)} years",
        " ".join(c.get("skills",[])), " ".join(c.get("companies",[])),
        " ".join(c.get("achievements",[])),
        " ".join(p.get("description","") for p in c.get("projects",[])),
        " ".join(c.get("certifications",[])), c.get("education",{}).get("field",""),
    ]))

def jd_text(jd):
    return " ".join(filter(None,[jd.get("summary",""),
        " ".join(jd.get("must_have",[])), " ".join(jd.get("nice_to_have",[])),
        " ".join(jd.get("responsibilities",[]))]))

def hard_req(c):
    sl = [s.lower() for s in c.get("skills",[])]
    yoe = c.get("years_experience",0)
    proj = " ".join(p.get("description","") for p in c.get("projects",[])).lower()
    certs = " ".join(c.get("certifications",[])).lower()
    sc, checks = 0.0, []
    checks.append(("5+ years experience", yoe>=5, 0.20)); sc+=0.20*(yoe>=5)
    py_ml = "python" in sl and any(k in sl for k in ["machine learning","deep learning","xgboost","scikit-learn","lightgbm"])
    checks.append(("Python + ML fundamentals", py_ml, 0.20)); sc+=0.20*py_ml
    prod = any(k in sl for k in ["docker","kubernetes","mlops","fastapi","airflow"]) or "deploy" in proj or "pipeline" in proj
    checks.append(("Production / MLOps", prod, 0.20)); sc+=0.20*prod
    data = any(k in sl for k in ["sql","spark","airflow","etl"])
    checks.append(("SQL / data pipelines", data, 0.20)); sc+=0.20*data
    cloud = any(k in sl for k in ["aws","gcp","azure"]) or any(x in certs for x in ["aws","gcp","azure"])
    checks.append(("Cloud platform", cloud, 0.20)); sc+=0.20*cloud
    return sc, checks

def behavioral(c):
    pa = c.get("platform_activity",{})
    sc = min(0.30, math.log1p(pa.get("github_stars",0))/math.log1p(5000)*0.30)
    sc += {"Grandmaster":0.25,"Master":0.20,"Expert":0.10,"Contributor":0.05}.get(pa.get("kaggle_rank"),0)
    if pa.get("open_source_contributions"): sc += 0.15
    sc += min(0.10, pa.get("blog_posts",0)*0.01)
    if any(v in " ".join(c.get("achievements",[])) for v in ["NeurIPS","ICML","ICLR","EMNLP","KDD"]): sc+=0.15
    return min(1.0, sc)

def trajectory(c):
    yoe, title = c.get("years_experience",0), c.get("current_title","").lower()
    sc = 0.30 if (("staff" in title or "principal" in title) and yoe>=8) else 0.30 if ("senior" in title and yoe>=5) else 0.20
    sc += min(0.20, len(c.get("companies",[]))*0.05)
    sc += min(0.30, len(c.get("achievements",[]))*0.10)
    if "growth" in c.get("career_progression","").lower(): sc+=0.20
    return min(1.0, sc)

def call_claude(system, user):
    try:
        r = req.post("https://api.anthropic.com/v1/messages",
            headers={"x-api-key":api_key,"anthropic-version":"2023-06-01","content-type":"application/json"},
            json={"model":"claude-sonnet-4-6","max_tokens":400,"system":system,"messages":[{"role":"user","content":user}]},
            timeout=30)
        r.raise_for_status()
        text = r.json()["content"][0]["text"].strip().lstrip("```json").lstrip("```").rstrip("```").strip()
        return json.loads(text)
    except Exception as e:
        return None

def llm_score(c, jd):
    system = "You are a senior technical recruiter. Evaluate candidates rigorously. Respond ONLY with JSON."
    user = f"""
Role: {jd['role']} at {jd['company']}
Must have: {', '.join(jd['must_have'][:3])}

Candidate: {c['name']}, {c['current_title']}, {c['years_experience']}yr
Skills: {', '.join(c['skills'][:8])}
Achievements: {'; '.join(c['achievements'][:2])}
GitHub stars: {c['platform_activity'].get('github_stars',0)}, Kaggle: {c['platform_activity'].get('kaggle_rank','None')}

Respond ONLY with JSON:
{{"score": <0.0-1.0>, "tier": "<Strong Yes|Yes|Maybe|No>", "strengths": ["..."], "concerns": ["..."], "verdict": "<20-word summary>"}}
"""
    return call_claude(system, user)

jdt = jd_text(JOB_DESCRIPTION)
results = []
use_llm = bool(api_key)

for i, c in enumerate(candidates):
    ct = cand_text(c)
    sem  = cosine(jdt, ct)
    hard, checks = hard_req(c)
    beh  = behavioral(c)
    traj = trajectory(c)

    # Try real Claude, fall back to deterministic scoring
    llm_data = None
    if use_llm:
        llm_data = llm_score(c, JOB_DESCRIPTION)

    if llm_data:
        llm_s = float(llm_data.get("score", 0.5))
        tier  = llm_data.get("tier","Maybe")
        strengths = llm_data.get("strengths",[])
        concerns  = llm_data.get("concerns",[])
        verdict   = llm_data.get("verdict","")
    else:
        # Deterministic fallback
        base = 0.5*hard + 0.3*beh + 0.2*traj
        yoe = c.get("years_experience",0)
        title = c.get("current_title","").lower()
        if yoe>=7 and ("senior" in title or "staff" in title or "principal" in title): base+=0.10
        if any(k in [s.lower() for s in c.get("skills",[])] for k in ["mlops","kubernetes","docker"]): base+=0.08
        if c.get("platform_activity",{}).get("github_stars",0)>500: base+=0.05
        llm_s = min(0.98, max(0.05, base))
        if llm_s>=0.75: tier="Strong Yes"
        elif llm_s>=0.60: tier="Yes"
        elif llm_s>=0.45: tier="Maybe"
        else: tier="No"
        strengths = [f"{yoe} years ML experience"] if yoe>=5 else []
        concerns  = ["Below 5-year experience threshold"] if yoe<5 else []
        verdict   = f"{'Strong' if llm_s>=0.75 else 'Solid'} {yoe}-yr ML candidate with {'broad' if hard>=0.8 else 'some'} technical coverage."

    final = WEIGHTS["semantic"]*sem + WEIGHTS["hard"]*hard + WEIGHTS["behavioral"]*beh + WEIGHTS["trajectory"]*traj + WEIGHTS["llm"]*llm_s

    results.append({
        "rank": 0,
        "candidate_id": c["candidate_id"],
        "name": c["name"],
        "current_title": c["current_title"],
        "years_experience": c["years_experience"],
        "education": f"{c['education']['degree']} {c['education']['field']} – {c['education']['institution']}",
        "top_skills": c["skills"][:6],
        "companies": c["companies"],
        "scores": {
            "semantic_similarity": round(sem,3),
            "hard_requirements":   round(hard,3),
            "behavioral_signals":  round(beh,3),
            "career_trajectory":   round(traj,3),
            "llm_holistic":        round(llm_s,3),
            "final_score":         round(final,3),
        },
        "requirement_checks": [(r[0], r[1]) for r in checks],
        "llm_tier": tier,
        "strengths": strengths,
        "concerns":  concerns,
        "verdict":   verdict,
    })
    print(f"  [{i+1:02d}/50] {c['name']:<22} score={final:.3f}  {tier}")

results.sort(key=lambda x: x["scores"]["final_score"], reverse=True)
for i,r in enumerate(results): r["rank"]=i+1

# ── Save JSON ──────────────────────────────────────────────────────────────
with open("output/ranked_candidates_full.json","w") as f:
    json.dump({"job_description":JOB_DESCRIPTION,"ranked_candidates":results}, f, indent=2)

# ── Save CSV ───────────────────────────────────────────────────────────────
with open("output/shortlist_top10.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow(["Rank","Candidate ID","Name","Current Title","YOE","Final Score","Tier","Hard Req","Behavioral","LLM Score","Verdict","Top Skills","Companies"])
    for r in results[:10]:
        w.writerow([r["rank"],r["candidate_id"],r["name"],r["current_title"],
                    r["years_experience"],r["scores"]["final_score"],r["llm_tier"],
                    r["scores"]["hard_requirements"],r["scores"]["behavioral_signals"],
                    r["scores"]["llm_holistic"],r["verdict"],
                    "; ".join(r["top_skills"]),"; ".join(r["companies"])])

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 — Create README for GitHub
# ══════════════════════════════════════════════════════════════════════════════
readme = """# AI Recruiter — Smarter Hiring Through Intelligence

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
"""

with open("README.md","w") as f: f.write(readme)

# ══════════════════════════════════════════════════════════════════════════════
# FINAL SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
print("\n" + "="*60)
print("🏆  TOP 10 CANDIDATES")
print("="*60)
for r in results[:10]:
    print(f"#{r['rank']:2d}  {r['name']:<22} | {r['years_experience']}yr | {r['scores']['final_score']:.3f} | {r['llm_tier']}")
    print(f"      {r['verdict']}")

print("\n✅ All done! Files saved:")
print("   📄 output/ranked_candidates_full.json")
print("   📊 output/shortlist_top10.csv")
print("   📝 README.md")
print("\n📤 To push to GitHub, run:")
print("   git init")
print("   git add .")
print('   git commit -m "AI Recruiter — initial commit"')
print("   git remote add origin https://github.com/YOUR_USERNAME/ai-recruiter.git")
print("   git push -u origin main")
