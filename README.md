# ⚡ SEO Multi-Agent System (AutoGen v0.4 & Streamlit)

An automated, multi-agent content generation pipeline built with **AutoGen v0.4** and **Streamlit**. This application coordinates specialized AI agents (Research, Writing, SEO Optimization) to produce complete, publish-ready content from a single topic input.

---

## 🌟 Key Features

* **Multi-Agent Orchestration**: Sequential, specialized workflow utilizing AutoGen's `RoundRobinGroupChat`.
* **3-Stage Pipeline**:
  1. **Research Agent**: Analyzes topic, target audience pain points, and keyword strategy.
  2. **Content Writer Agent**: Drafts simple, engaging, conversion-focused content based on research.
  3. **SEO Optimizer Agent**: Enhances headings, adds meta tags, slug, FAQs, and ensures natural keyword placement.
* **Modern UI**: Styled dark-mode Streamlit interface with responsive cards and clean typography.
* **Flexible Content Formats**: Supports Blog Posts, LinkedIn Posts, YouTube Scripts, and Instagram Carousels.

---

## 🛠️ Project Structure

```text
├── seo_agent.py          # Main application script (Streamlit + AutoGen logic)
├── requirements.txt      # Required Python package dependencies
├── .env                  # Environment file for storing OpenAI API keys (Optional)
└── README.md             # Documentation
