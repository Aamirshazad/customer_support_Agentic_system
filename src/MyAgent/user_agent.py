from typing import Literal, Any

from langchain.chat_models import init_chat_model
from langgraph_supervisor import create_supervisor

from src.MyAgent.prompts import supervisor_prompt
from src.MyAgent.subagents.invoice_agent import invoice_info
from src.MyAgent.subagents.music_agent import music_catlog


llm = init_chat_model("openai:gpt-4.1")


def use_order(state):
    """this function use to get user info"""
    return "this message ok"


def user_order(state):
    """this function use to get user info"""
    return "this message ok"


supervisor_agent = create_supervisor(
    model=llm,
    prompt=supervisor_prompt,
    tools=[user_order],
    agents=[music_catlog, invoice_info ],
    post_model_hook=use_order,
    
).compile(name="supervisor_agent")





