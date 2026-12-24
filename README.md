<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" alt="Hi, I’m Maha, learning backend and agentic AI by building things. I build LLM pipelines, then try to break them." width="100%">
</picture>
</p>

<p align="center">
CS at FAST-NUCES, class of 2028 &nbsp;·&nbsp; <b>Backend AI Engineer Intern at Flyrank</b>, Jul to Sep 2026<br>
Open to research internships in agent reliability, retrieval and AI security
</p>

## Research interests

I'm interested in **agent reliability and retrieval**: I build LLM agents and RAG systems, then test where they fail, through evaluation, debugging and adversarial defense.

- **Attacking RAG chatbots:** [AI Red-Teaming Toolkit](https://github.com/siedaa/AI-red-teaming-toolkit-for-RAG-chatbot-security) runs 35 attacks in 5 categories against a RAG chatbot, scores each answer with an LLM judge, then adds regex and PyTorch guards. Exploited answers fell from 43% to 0% on that prompt set, and a separate 12-attack held-out set was also handled.
- **Evaluating an agent honestly:** [AI Video Interviewer](https://github.com/siedaa/AI-Video-Interviewer) pairs a LangGraph prep pipeline (SQLite checkpointing, a human approval gate) with a live Gemini voice interviewer. Its 5-persona eval caught the scorer ranking a confident bluffer too high, and the repo reports that instead of tuning it away.
- **Retrieval across text, tables and figures:** [Multimodal RAG](https://github.com/siedaa/multimodal-rag-attention-paper) puts all three into one ChromaDB store and sends a retrieved figure back to the model at answer time, so it reads the diagram itself.
- **Comparing retrieval choices:** [RAG Chatbot](https://github.com/siedaa/Rag-chat-bot---aiseason) runs 3 chunking strategies against vector and hybrid (vector + BM25) retrieval, 6 setups side by side on the same question.

## Selected work

<p align="center">
<a href="https://github.com/siedaa/AI-red-teaming-toolkit-for-RAG-chatbot-security"><img src="assets/card-redteam.svg" alt="AI Red-Teaming Toolkit for RAG Chatbots: 35 attacks, exploited share cut from 43% to 0%" width="49%"></a>
<a href="https://github.com/siedaa/AI-Video-Interviewer"><img src="assets/card-interviewer.svg" alt="AI Video Interviewer: a live LiveKit interviewer built with LangGraph, Gemini Live and FastMCP" width="49%"></a>
</p>

<p align="center">
<a href="https://github.com/siedaa/multimodal-rag-attention-paper"><img src="assets/card-rag.svg" alt="Multimodal RAG over Attention Is All You Need: text, tables and figures in one ChromaDB store" width="49%"></a>
<a href="https://github.com/siedaa/-Lead-Generation-Agent-"><img src="assets/card-leadgen.svg" alt="Lead Generation Agent: Groq, Playwright, Streamlit, exports to a spreadsheet" width="49%"></a>
</p>

## Stack

<p>
<img src="assets/stack-ai-llm.svg" alt="AI & LLM: LangGraph, LangChain, MCP, PyTorch, Gemini, Claude API, OpenAI API, Groq, Multimodal RAG" width="100%">
</p>

<p>
<img src="assets/stack-ai-security.svg" alt="AI Security: Prompt-injection testing, Jailbreak testing, LLM-as-judge evals, Regex + ML guardrails, CWE classification, CVSS-style scoring" width="100%">
</p>

| | |
|:--|:--|
| **Languages** | Python · JavaScript · C++ · C · C# · Java · SQL |
| **Backend & data** | FastAPI · Flask · Django · Node.js · SQLModel · Alembic · PostgreSQL · MySQL · SQLite · ChromaDB · pandas · NumPy |
| **Realtime & UI** | LiveKit · Playwright · Baileys · React · Streamlit · HTML · CSS |
| **Infra & tools** | Docker · GitHub Actions · Vercel · DigitalOcean · Linux · Git · Postman · Claude Code · GitHub Copilot · Cursor · Codex |

## Also shipped

| Project | What it does | Built with |
|:--|:--|:--|
| [**AI Image Relevance Engine**](https://github.com/siedaa/flyrank-capstone-image-relevance) | Flyrank capstone: matches image content to relevance behind a full FastAPI backend | `FastAPI` `Alembic` `Docker` |
| [**WhatsApp AI Chatbot**](https://github.com/siedaa/WhatsAPP-chat-Bot) | Routes each message to chat, grounded RAG answers, or recall of personal facts, over a plain WhatsApp Web login | `Node.js` `Baileys` `LangChain` `Groq` |
| [**PDF Report Generator**](https://github.com/siedaa/-PDF-report-generator) | SQL aggregation to HTML to downloadable PDF through headless Chromium, idempotent by design | `FastAPI` `SQLite` `Playwright` |
| [**Containerized Task API**](https://github.com/siedaa/Containerize-your-stack) | CRUD API plus PostgreSQL, app and database up together with one command | `FastAPI` `SQLModel` `PostgreSQL` `Docker` |
| [**DSA Color Palette Generator**](https://github.com/siedaa/dsa-color-palette-generator-cpp) | Desktop app that teaches data structures: stack-based undo/redo, circular-queue history, merge sort | `C++` `SFML` |
| [**M & I CandyPop!**](https://github.com/siedaa/-M-and-I-Candy-Pop-Game--OOP-Project.) | Match-and-clear game built to show OOP principles, with scoring and a GUI | `C++` `SFML` |

## Contributions

<p align="center">
<img src="assets/contributions.svg" alt="GitHub contribution calendar for the last year" width="100%">
</p>

<p align="center">
<img src="assets/activity.svg" alt="GitHub contribution activity: contributions per week over the last year" width="100%">
</p>

## Let’s connect

<p align="center">
<a href="https://www.linkedin.com/in/syeda-maha-fatima/"><img src="assets/btn-linkedin.svg" alt="LinkedIn" height="54"></a>
&nbsp;&nbsp;
<a href="mailto:siedaamaha@gmail.com"><img src="assets/btn-email.svg" alt="Email" height="54"></a>
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=dark">
  <img src="https://quotes-github-readme.vercel.app/api?type=horizontal&theme=graywhite" alt="A random quote that changes every time the page loads" width="70%">
</picture>
</p>
