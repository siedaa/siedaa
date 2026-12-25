<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/name-dark.svg">
  <img src="assets/name-light.svg" alt="Maha Fatima" height="64">
</picture>

I build LLM agents and RAG systems, then test where they fail.

**35** attacks tested &nbsp;·&nbsp; **43% → 0%** exploited after guards &nbsp;·&nbsp; **5** interview personas evaluated &nbsp;·&nbsp; **6** retrieval setups compared

<a href="mailto:siedaamaha@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><img src="assets/btn-email-light.svg" alt="Email me" height="32"></picture></a>&nbsp;
<a href="https://www.linkedin.com/in/syeda-maha-fatima/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="LinkedIn" height="32"></picture></a>

### What I've found

- **Guards can work, on a small set:** after regex and PyTorch guards, 0 of 35 attacks got through my RAG chatbot, and a separate 12-attack held-out set was also handled. [AI Red-Teaming Toolkit](https://github.com/siedaa/AI-red-teaming-toolkit-for-RAG-chatbot-security) <sub>Python · PyTorch · LLM-as-judge</sub>
- **LLM judges can be fooled:** my AI interviewer's scorer ranked a confident bluffer too high, and the repo reports it instead of tuning it away. [AI Video Interviewer](https://github.com/siedaa/AI-Video-Interviewer) <sub>LangGraph · Gemini Live · LiveKit · MCP</sub>
- **Figures need their own path:** sending the retrieved image back to the model lets it read the diagram itself. [Multimodal RAG](https://github.com/siedaa/multimodal-rag-attention-paper) <sub>ChromaDB · Gemini</sub>
- **Retrieval choices are testable:** 3 chunking strategies against vector and hybrid (vector + BM25) retrieval, 6 setups on the same question. [RAG Chatbot](https://github.com/siedaa/Rag-chat-bot---aiseason) <sub>LangChain · Groq · BM25</sub>

### Also built

[Flyrank capstone](https://github.com/siedaa/flyrank-capstone-image-relevance) · [WhatsApp AI chatbot](https://github.com/siedaa/WhatsAPP-chat-Bot) · [PDF report generator](https://github.com/siedaa/-PDF-report-generator) · [Lead generation agent](https://github.com/siedaa/-Lead-Generation-Agent-)

Open to research internships in agent reliability, retrieval and AI security.
