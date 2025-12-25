# 🤖 JobHuntBot: Agentic AI Assistant

**JobHuntBot** is an autonomous AI agent built to automate the job search and application process. It uses the **Model Context Protocol (MCP)** to bridge a **Gemini 2.0** brain with local tools and a persistent memory bank.

## 🚀 Project Overview
This project demonstrates a complete Agentic workflow where the AI:
1.  **Reasons** about a user's request.
2.  **Accesses** local memory (Resume/Profile) via MCP tools.
3.  **Matches** skills to job descriptions autonomously.
4.  **Drafts** personalized outreach materials.

## 🛠️ Tech Stack
* **Runtime:** Python 3.13+ (via `uv`)
* **LLM:** Google Gemini 2.0 Flash
* **Protocol:** Model Context Protocol (MCP)
* **SDK:** `google-genai`

## 📂 Structure
* `agent.py`: The autonomous orchestration loop.
* `server.py`: The MCP server hosting Python tools.
* `memory/my_profile.md`: The agent's long-term knowledge base.

## 🔧 Installation & Setup
1. **Install uv:** `curl -LsSf https://astral.sh/uv/install.sh | sh`
2. **Sync Project:** `uv sync`
3. **Set API Key:** `export GEMINI_API_KEY='your_key_here'`
4. **Run Agent:** `uv run python agent.py`

## 🧠 Example Prompts
* "Read my resume and tell me my email address."
* "Based on my Edge AI experience, am I a good fit for a Backend role?"
* "Find my core skills and draft a cold email to a hiring manager at Google."