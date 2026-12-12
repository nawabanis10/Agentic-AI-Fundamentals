from agno.agent import Agent

# from agno.models.openai import OpenAIResponses
# from agno.models.google import Gemini
from agno.models.groq import Groq
# from agno.tools.duckduckgo import DuckDuckGoSearch
# from agno.tools.csv_toolkit import CsvTools
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv
load_dotenv()

def build_agent():
        return Agent(
            model=
                Groq(id="openai/gpt-oss-120b"),
                tools=[YFinanceTools()],
                markdown = True,
                add_datetime_to_context=True,
                description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
                instructions=["Format your response using markdown and use tables to display data where possible."],
                debug_mode = True
                
            
        )
finance_agent = build_agent()

finance_agent.print_response("Share the NVDA stock price and analyst recommendations", markdown=True)