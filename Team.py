from agno.agent import Agent

from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv
load_dotenv()

english_agent = Agent(name="English Agent", role="You answer questions in English")
chinese_agent = Agent(name="Chinese Agent", role="You answer questions in Chinese")
urdu_agent = Agent(name="Urdu Agent", role="You answer questions in Urdu")

team = Team(name = "Answer and Translation Team",
            members=[english_agent, chinese_agent, urdu_agent],
            model=Groq(id="openai/gpt-oss-120b"),
            markdown = True,
            show_members_responses=True,
            add_datetime_to_context=True,
            instructions=["All Agents should answer the question in their respective languages. The English Agent should also provide a translation of the other agents' responses into English."]
)



team.print_response("what is the capital of Pakistan?", markdown=True)