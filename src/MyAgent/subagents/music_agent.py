from typing import Any

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from src.MyAgent.subagents.prompts import music_assistant
from src.MyAgent.subagents.tools import get_albums_by_artist, get_songs_by_genre, get_tracks_by_artist, check_for_songs

llm = init_chat_model("openai:gt-4o")

def use_order(state):
    """this function use to get user info"""
    return "this message ok"

music_catlog: Any = create_agent(
    model=llm,
    prompt=music_assistant,
    tools=[get_albums_by_artist, get_songs_by_genre, get_tracks_by_artist, check_for_songs],
    post_model_hook=use_order,
    name="music_agent"
)
