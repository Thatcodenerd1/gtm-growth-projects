# Mansi More — GTM & Growth Portfolio

> Finance x Applied Problem Solving @ Minerva University | GTM Intern @ Social Capital Inc. | CFA Level I Candidate

I build tools that sit at the intersection of **data and go-to-market strategy** — signal finders, scoring models, and analytics pipelines that help teams identify the right accounts, reach them at the right moment, and measure what's working.

---

## Projects

### 1. [GTM Signal Tracker](./gtm-signal-tracker/)
*Python · NewsAPI · Pandas · NLP*

A lightweight tool that continuously monitors company news to surface **buying signals** — leadership changes, funding rounds, market expansions, and product launches — for a defined list of target accounts. Built to solve the exact problem GTM teams face: reaching the right company with the right message at the right time.

**What it does:**
- Ingests company news via NewsAPI and RSS feeds
- Classifies signals by type (hiring signal, funding, expansion, technology change)
- Scores urgency and outputs a prioritized trigger report (CSV + summary email draft)
- Filters noise using keyword matching + simple sentiment classification

Built as a practical extension of account signal tracking work at Social Capital Inc. to prioritize outreach.

---

### 2. [Employee Review Sentiment Pipeline](./review-sentiment-pipeline/)
*Python · NLTK · TextBlob · Pandas · Matplotlib*

An NLP pipeline for analyzing large volumes of employee/customer reviews to extract themes, sentiment trends, and friction points. Built from analysis of 500+ Glassdoor and Indeed reviews to inform onboarding strategy for 12,000+ employees.

**What it does:**
- Scrapes or ingests review data (CSV or API)
- Runs sentence-level sentiment scoring (TextBlob) + keyword extraction (NLTK)
- Clusters themes using TF-IDF and frequency analysis
- Outputs an executive summary with visualized sentiment trends and top friction themes

---

### 3. [ICP Lead Scoring Model](./icp-lead-scorer/)
*Python · Pandas · Excel · Streamlit*

An interactive lead scoring tool that takes a list of companies and scores them against a configurable Ideal Customer Profile (ICP). Designed for early-stage GTM teams building their first structured outbound process.

**What it does:**
- Takes company attributes (size, industry, tech stack, funding stage, headcount growth) as input
- Weights each dimension against a configurable ICP definition
- Outputs a ranked lead list with score breakdowns and fit rationale
- Includes an Excel export for CRM upload (Salesforce-ready format)

---

## Background

I've spent the past year building GTM muscle across the full funnel — from sourcing and outreach (Social Capital Inc., 180 Degrees Consulting) to event execution and field marketing (Brown University, Superpower) to data-driven analysis (Amazon). These projects are the technical artifacts of that work: tools I wished existed while doing the job.

**Languages & Tools:** Python (Pandas, NumPy, NLTK, TextBlob), SQL, Salesforce, Tableau, Excel (Advanced), Marketo, HubSpot, Google Workspace

mansi.more@uni.minerva.edu · [LinkedIn](https://linkedin.com/in/mansimore1) · [GitHub](https://github.com/Thatcodenerd1)
