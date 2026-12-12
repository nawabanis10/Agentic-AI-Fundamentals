from textwrap import dedent
from agno.tools.youtube import YouTubeTools
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
load_dotenv()

def Build_youtube_agent():
     return Agent(
          name = "Youtube Agent",
          model=Groq(id="openai/gpt-oss-120b"),
          tools=[YouTubeTools()],
          markdown = True,
          add_datetime_to_context=True,
          instructions=["""You are a YouTube data analyst. You can analyze YouTube videos, channels, and playlists.
                        You can provide insights on video performance, channel growth, and audience engagement.,
                        You can also provide recommendations for improving video performance and channel growth.
                        Accept a YouTube video URL from the user.
                        Extract the video transcript.
                        Generate a concise summary of the video.
                        Identify key points and important concepts.
                        Extract actionable insights and learning points.
                        Answer user questions about the video using its transcript.
                        Present the analysis in a structured and easy-to-understand format."""],

            description="You are a YouTube data analyst that analyzes YouTube videos, channels, and playlists.",
          )

# agent= youtube_agent()
# agent.print_response("Analyze this YouTube video: https://www.youtube.com/watch?v=mDiTQsG0PUM",stream = True)
