import os
import requests
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


@tool
def google_search(query: str) -> str:
  """Search Google using SerpAPI for current information."""
  api_key = os.getenv("SERPAPI_API_KEY", "").strip()
  if not api_key:
    return "Missing SERPAPI_API_KEY."
  try:
    resp = requests.get(
        "https://serpapi.com/search.json",
        params={"engine": "google", "q": query, "api_key": api_key},
        timeout=20,
    )
    data = resp.json()
  except Exception as e:
    return f"Search request failed: {e}"

  if "error" in data:
    return f"SerpAPI error: {data['error']}"

  results = data.get("organic_results", [])[:3]
  if not results:
    return "No search results found."
  return "\n".join(
      f"- {r.get('title')}: {r.get('snippet')} ({r.get('link')})"
      for r in results
  )


wiki_wrapper = WikipediaAPIWrapper(
    top_k_results=2,
    doc_content_chars_max=1000,
    wiki_client_kwargs={
        "headers": {"User-Agent": "PortfolioAgent/1.0 (student project)"}
    },
)
wiki_tool = WikipediaQueryRun(api_wrapper=wiki_wrapper)


@tool
def calculator(expression: str) -> str:
  """Evaluate a math expression like '25 * 48' or '(120 + 45) / 5'."""
  allowed = set("0123456789+-*/(). ")
  if not expression or not set(expression).issubset(allowed):
    return "Invalid math expression."
  try:
    return str(eval(expression, {"__builtins__": None}, {}))
  except Exception:
    return "Unable to calculate the expression."


def extract_text(content) -> str:
  if isinstance(content, str):
    return content
  if isinstance(content, list):
    return "\n".join(
        part.get("text", "") if isinstance(part, dict) else str(part)
        for part in content
    )
  return str(content)


def build_agent():
  llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)
  return create_agent(
      model=llm,
      tools=[google_search, wiki_tool, calculator],
      system_prompt=(
          "You are a helpful AI assistant. Use google_search for current info, "
          "wikipedia for general facts, and calculator for math. Always reply in plain text."
      ),
  )


def run_query(agent, question: str) -> str:
  res = agent.invoke({"messages": [{"role": "user", "content": question}]})
  return extract_text(res["messages"][-1].content)