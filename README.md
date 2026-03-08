<p align="center">
  <img src="assets/logo.png" width="200" alt="DS Skills Marketplace">
</p>

<h1 align="center">DS Skills Marketplace</h1>

<p align="center">
  <strong>🧠 Industrial-grade data science skills for AI coding assistants</strong>
  <br>
  <em>From data wrangling to model deployment — the complete DS lifecycle in your terminal.</em>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/Skills-79-22c55e.svg" alt="Skills">
  <img src="https://img.shields.io/badge/Commands-45-f97316.svg" alt="Commands">
  <img src="https://img.shields.io/badge/Plugins-10-8b5cf6.svg" alt="Plugins">
  <img src="https://img.shields.io/badge/SOTA-2025-ef4444.svg" alt="SOTA 2025">
</p>

<p align="center">
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-plugins">Plugins</a> •
  <a href="#-what-makes-this-different">Why This Repo</a> •
  <a href="#-sota-coverage">SOTA Coverage</a> •
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

## What is DS Skills?

A curated collection of **79 skills** and **45 commands** across **10 plugins** that turn your AI coding assistant into a senior data scientist. Compatible with **Claude Code**, **Gemini CLI**, **Cursor**, and other AI assistants.

> **Every skill is written from the perspective of a top-industry data scientist.** No toy examples — real production patterns from teams at Google, Meta, Alibaba, ByteDance, and top Kaggle grandmasters.

### 💡 Before DS Skills
```
You: "Build me a recommendation system"
AI:  "Here's a basic collaborative filtering matrix..."  😴
```

### 🚀 After DS Skills
```
You: /recommend Build a video recommendation system for 10M items
AI:  "I'll design a 4-stage pipeline:
      Recall: DSSM dual-tower + SASRec → FAISS ANN (top 1000)
      Pre-rank: distilled model (top 200)
      Rank: DIN with user behavior attention → BST for sequences
      Re-rank: PLE multi-task (CTR × watch_time) + DPP diversity
      Here's the full PyTorch implementation..."  🔥
```

---

## ⚡ Quick Start

```bash
# Clone the marketplace
git clone https://github.com/your-org/ds-skills.git

# Use with Claude Code
claude --plugin ./ds-skills

# Use with Gemini CLI
gemini --skill-path ./ds-skills
```

**Try these commands:**
```bash
/clean my_messy_data.csv              # Auto-clean any dataset
/eda customer_data.parquet            # Full EDA in seconds
/train-model Predict churn            # End-to-end ML pipeline
/recommend Build product recs         # Industrial rec system
/forecast Revenue next 6 months       # SOTA time series
/build-rag Internal docs Q&A system   # Production RAG pipeline
/query Top users by revenue last 90d  # Natural language → SQL
/analyze-test Our A/B test results    # Statistical analysis
```

---

## 🔌 Plugins

| # | Plugin | Skills | Cmds | What You Get |
|:-:|--------|:------:|:----:|-------------|
| 1 | [**Data Wrangling**](ds-data-wrangling/) | 8 | 5 | Cleaning, imputation (MICE, KNN), outliers, feature engineering, synthetic data |
| 2 | [**Exploratory Analysis**](ds-exploratory-analysis/) | 8 | 4 | Auto-profiling, distributions, correlations, segments, trends, anomalies |
| 3 | [**Visualization**](ds-visualization/) | 8 | 4 | Chart selection guide, dashboards (Streamlit/Plotly), data storytelling (SCR) |
| 4 | [**Statistical Analysis**](ds-statistical-analysis/) | 9 | 5 | Hypothesis tests, Bayesian (PyMC), causal inference (DiD, PSM), survival |
| 5 | [**Machine Learning**](ds-machine-learning/) | 10 | 6 | XGBoost/LightGBM, **recommendation (DIN/DIEN/BST/DSSM/MMOE/PLE)**, SHAP |
| 6 | [**Deep Learning**](ds-deep-learning/) | 7 | 4 | **Mamba, Flash Attention, MoE**, NLP, CV, LLMs, **RAG, DPO/ORPO, LoRA** |
| 7 | [**MLOps**](ds-mlops/) | 7 | 4 | MLflow/W&B, Docker/K8s deployment, drift monitoring, Prefect/Airflow pipelines |
| 8 | [**SQL & Databases**](ds-sql-databases/) | 7 | 4 | Natural language → SQL, EXPLAIN optimization, schema design, dbt models |
| 9 | [**Business Analytics**](ds-business-analytics/) | 8 | 5 | A/B testing, cohort retention, funnels, KPI frameworks, CLV, demand forecasting |
| 10 | [**DS Toolkit**](ds-toolkit/) | 7 | 4 | Resume review, interview prep (SQL/ML/case), reports, code review |

<p align="center"><strong>79 skills · 45 commands · 10 plugins</strong></p>

---

## 🎯 Who Is This For?

| Role | Key Plugins | Example Commands |
|------|-------------|-----------------|
| **Data Analyst** | SQL, Visualization, Business Analytics | `/query`, `/visualize`, `/analyze-test` |
| **Data Scientist** | ML, Statistics, EDA, Deep Learning | `/train-model`, `/forecast`, `/recommend` |
| **ML Engineer** | Deep Learning, MLOps, ML | `/deploy`, `/build-rag`, `/fine-tune` |
| **Analytics Engineer** | SQL, Data Wrangling, Business Analytics | `/build-dbt`, `/clean`, `/define-kpis` |

---

## 🏆 SOTA Coverage

This isn't a textbook rewrite — it's a **practitioner's playbook** with cutting-edge techniques:

### 🤖 Recommendation Systems (Industrial)
```
Recall:    DSSM · SASRec · BERT4Rec · MIND · Swing · PinSage
Ranking:   DIN · DIEN · BST · DCN V2 · DeepFM · DLRM · SIM · FinalMLP
Multi-task: MMOE · PLE · ESMM
Re-ranking: DPP diversity · MMR · Slate optimization
```

### 🧬 Deep Learning
```
Architecture:  Mamba · Flash Attention v2 · MoE · RoPE · SwiGLU · GQA
Tabular DL:    TabPFN · FT-Transformer · TabNet · SAINT
Vision:        DINOv2 · ConvNeXt V2 · YOLOv10 · SAM 2 · FLUX
NLP/LLM:       Llama 3 · Mistral · Qwen 2.5 · DeBERTa-v3 · ModernBERT
Fine-tuning:   LoRA · QLoRA · DoRA · DPO · ORPO · Unsloth
```

### 📈 Time Series (Foundation Models Era)
```
Zero-shot:  TimesFM (Google) · Chronos (Amazon) · Moment · MOIRAI
DL models:  PatchTST · iTransformer · TFT · TimesNet
Classical:  Auto-ARIMA · ETS · Prophet · Theta
Hierarchy:  MinT reconciliation · Bottom-up · Middle-out
```

### 🔬 Causal & Statistical
```
Causal:     DiD · PSM · RD · IV · Synthetic Control · ITS
Bayesian:   PyMC · MCMC · DPO · Credible intervals · Bayes factors
Survival:   Kaplan-Meier · Cox PH · Competing risks
```

### 🔗 LLM Applications
```
RAG:        Hybrid search · Reranking · Semantic chunking · RAGAS eval
Agents:     ReAct · Multi-agent · Tool use · LangGraph
Alignment:  DPO · ORPO · SimPO · SFT → DPO pipeline
Evaluation: LLM-as-judge · Faithfulness · Hallucination detection
```

---

## 📁 Repository Structure

```
ds-skills/
├── 📄 README.md                           ← You are here
├── 📄 CONTRIBUTING.md
├── 📄 LICENSE (MIT)
├── 🐍 validate_plugins.py
├── 📦 .claude-plugin/marketplace.json
│
├── 📂 ds-data-wrangling/                  8 skills · 5 commands
├── 📂 ds-exploratory-analysis/            8 skills · 4 commands
├── 📂 ds-visualization/                   8 skills · 4 commands
├── 📂 ds-statistical-analysis/            9 skills · 5 commands
├── 📂 ds-machine-learning/               10 skills · 6 commands
├── 📂 ds-deep-learning/                   7 skills · 4 commands
├── 📂 ds-mlops/                           7 skills · 4 commands
├── 📂 ds-sql-databases/                   7 skills · 4 commands
├── 📂 ds-business-analytics/              8 skills · 5 commands
└── 📂 ds-toolkit/                         7 skills · 4 commands
```

Each plugin follows the same structure:
```
ds-{plugin-name}/
├── .claude-plugin/plugin.json    # Plugin manifest
├── README.md                     # Plugin overview
├── skills/
│   └── {skill-name}/SKILL.md     # Skill definition
└── commands/
    └── {command-name}.md          # Command workflow
```

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md).

**High-impact areas:**
- 🆕 New skills (reinforcement learning, graph neural networks, federated learning)
- 📈 SOTA updates (new papers, benchmark results)
- 🌍 Translations (Chinese, Japanese, Korean)
- 🐛 Bug fixes and improvements

---

## 📜 License

MIT — use it however you want.

---

<p align="center">
  <strong>⭐ If this repo helps your data science work, give it a star!</strong>
  <br>
  It helps others discover these skills and motivates us to keep updating.
</p>

<p align="center">
  <sub>Built with ❤️ by the DS Skills community</sub>
</p>
