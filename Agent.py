from agno.agent import Agent

# from agno.models.openai import OpenAIResponses
from agno.models.google import Gemini
# from agno.models.groq import Groq
# from agno.tools.duckduckgo import DuckDuckGoSearch
from agno.tools.csv_toolkit import CsvTools

from dotenv import load_dotenv
load_dotenv()

def build_agent():
        return Agent(
            model=
                Gemini(id="gemini-3.8-flash", temperature=0.2, max_output_tokens=2000),
                tools=[CsvTools(csvs=["heart.csv"])],
                markdown = True,
                instructions =  ["Help users with complete CSV data analysis and processing",
                                "First always get the list of files",
                                "Then check the columns in the file",
                                "Run queries and provide detailed analysis",
                                "Support all CSV operations and transformations"],
                add_datetime_to_context=True
                
            
        )
agent = build_agent()

agent.print_response("Analyze this heart disease dataset and find the top 5 people who have more chance of having heart disease.")