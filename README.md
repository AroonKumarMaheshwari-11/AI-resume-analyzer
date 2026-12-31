# 📄 AI Resume Analyzer & Career Copilot

**AI-powered ATS scoring, Gemini resume rewriting, mock interviews & live job matching.**

![Dashboard Preview](assets/dashboard_preview.png)

🔗 **Live App:** https://ai-resume-analyzer-6fyqzmczo7xbmn2afrmzkg.streamlit.app

## ✨ Key Features

- **📊 ATS Compatibility & Score Breakdown** — 0–100 score with visual gauge and weighted breakdown across sections, keywords, action verbs, quantifiable results, and length.
- **✨ Gemini AI Resume Rewriter & Cover Letter** — Rewrites weak resume bullets into quantified, ATS-optimized achievements and generates a tailored recruiter cover letter/cold email.
- **🎯 Personalized AI Mock Interview** — Generates 5 custom technical & behavioral questions from your actual CV and evaluates your answers with a 1–10 score and sample strong answer.
- **🚀 45-Role Career Matching & Live Remote Jobs** — Semantic skill inference (`sentence-transformers`) paired with real-time remote job listings from RemoteOK.
- **💾 Persistent Session State & HTML Report Export** — Seamless multi-tab experience without state resets, plus downloadable HTML analysis reports.

## 🛠 Tech Stack

- **Frontend & App:** Python, Streamlit, Plotly
- **Generative AI & NLP:** Google Gemini API (`google-genai`), `sentence-transformers`
- **Document Parsing:** PyMuPDF (`fitz`), `pypdf`, `python-docx`
- **Automation:** GitHub Actions scheduled keep-alive workflow

## 🚀 Run Locally

```bash
git clone https://github.com/AroonKumarMaheshwari-11/AI-resume-analyzer.git
cd AI-resume-analyzer
pip install -r requirements.txt
streamlit run app.py
```

Add your `GEMINI_API_KEY` in `.streamlit/secrets.toml` before running locally.

## 👤 Developer

**Aroon Kumar Maheshwari** — 2nd Year IT Student | AI/ML & Python Developer  
[GitHub](https://github.com/AroonKumarMaheshwari-11) • [LinkedIn](https://linkedin.com)



