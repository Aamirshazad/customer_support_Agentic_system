from typing import Any

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from src.MyAgent.subagents.tools import invoice_tools
from src.MyAgent.subagents.prompts import invoice_subagent_prompt
llm = init_chat_model("openai:gpt-4o")

def use_order(state):
    """this function use to get user info"""
    return "this message ok"

invoice_info: Any = create_agent(
    model = llm,
    prompt = invoice_subagent_prompt,
    tools = invoice_tools,
    post_model_hook=use_order,
    name="invoices_agent"
)