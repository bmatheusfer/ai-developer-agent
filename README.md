# AI Developer Assistant Agent

An advanced Python-based autonomous agent built using **LangChain** and **OpenAI's GPT-3.5-Turbo**. This assistant uses custom tool calling capabilities to dynamically fetch web documentation, answer complex technical queries, and auto-format Python code using the `Black` formatter.

## 🚀 Features
- **Autonomous Tool Selection:** The agent decides whether it needs to parse web data or execute system scripts based on the user's prompt.
- **Documentation Web Scraper Tool:** Extracts real-time documentation text from any URL and passes it as context to the LLM.
- **Code Formatter Tool:** Integrates with the system environment to automatically format Python files via `Black` and `Poetry`.
- **Environment Aware:** Managed smoothly using Poetry dependencies and secure environment variables.

## 🛠️ Tech Stack
- **Core Orchestration:** LangChain / LangChain Core
- **LLM Engine:** OpenAI API (GPT-3.5-Turbo)
- **Code Quality:** Black Formatter, Poetry
- **Web Interaction:** Custom Scraper (via `scrapper.py`)

## 📦 Installation & Setup

1. Clone the repository:
   ```bash
   git clone [https://github.com/bmatheusfer/ai-developer-agent.git](https://github.com/bmatheusfer/ai-developer-agent.git)
   cd ai-developer-agent