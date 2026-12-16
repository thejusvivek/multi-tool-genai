# 🤖 Multi-Tool Gen AI Agent

A conversational AI assistant built with **Google Gemini**, **LangChain**, and **Streamlit** that dynamically selects between real-time web search, Wikipedia lookup, and a safe Python math calculator to answer user queries.

---

## ✨ Features
- **Live Web Search (SerpAPI):** Fetches up-to-date news, current events, and real-time information from Google Search.
- **Wikipedia Knowledge Lookup:** Retrieves structured background facts, biographies, and general knowledge summaries.
- **Safe Math Calculator:** Evaluates arithmetic expressions accurately without relying on LLM guesswork.
- **Interactive Streamlit Chat UI:** Maintains session chat history with clear user/assistant message bubbles and loading indicators.
- **Experimentation Notebook:** Includes `genai.ipynb` documenting tool setup and agent testing.

---

## 🛠️ Tech Stack
- **LLM:** Google Gemini (`gemini-3.5-flash-lite`) via `langchain-google-genai`
- **Agent Framework:** LangChain (`create_agent`, custom `@tool` definitions)
- **Tools:** SerpAPI (`google-search-results`), Wikipedia (`wikipedia`), Python math evaluator
- **Frontend:** Streamlit
- **Environment Management:** `python-dotenv`

---

## 📂 Project Structure
```text
multi-tool-genai/
├── app.py              # Streamlit chat interface
├── agent.py            # Gemini LLM, custom tools, and agent builder
├── genai.ipynb         # Jupyter Notebook for prototyping and testing
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .env and local cache files
└── README.md           # Project documentation
