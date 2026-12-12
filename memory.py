from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint
from dotenv import load_dotenv

load_dotenv()

db=SqliteDb(db_file="agno.db")
db.clear_memories()

def build_agent():
        return Agent(
            db=db,
            model=
                Groq(id="openai/gpt-oss-120b"),
                 
                markdown = True,
                add_history_to_context=True,
                add_datetime_to_context=True,
                 
                
            
        )
agent = build_agent()

user_id = "@nawab10"
agent.print_response("what is the best LLM model till now ?.", user_id=user_id)
agent.print_response("why it is champion GPT‑4.5‑Turbo ? and what is its main features .",user_id=user_id)
pprint(agent.get_memories(user_id=user_id))

