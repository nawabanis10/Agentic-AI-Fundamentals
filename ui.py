import streamlit as st
from youtube_analyzer import Build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    layout="centered"
)
st.title("▶️ AI YouTube Video Analyzer")

@st.cache_resource

def get_agent():
    return Build_youtube_agent()

agent = get_agent()

#input
video_url = st.text_input("Enter YouTube Video Link")

Button = st.button("Analyze Video")

if video_url and Button:
    with st.spinner("Analyzing Video..."):
        response = agent.run(f"Analyze this YouTube video: {video_url}")
         
    st.markdown("Analysis of the Video")
    st.markdown(response.content)
