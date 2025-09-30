from typing import Literal, Any

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.types import Command
from langgraph.graph import START, StateGraph, END

from src.MyAgent.schemas import State, RouterSchema
from src.MyAgent.tools.default.email_tools import search_files
from src.MyAgent.prompts import supervisor_prompt


llm = init_chat_model("openai:gpt-4.1")
llm_router = llm.with_structured_output(RouterSchema)


def router(state: State) -> Command[Literal["delivery_agent", "order_agent", "info_agent"]]:
    """this is router to route ticket to appropriate agent"""

    prompt = supervisor_prompt

    result = llm_router.invoke(
        [SystemMessage(system_prompt)] + state["messages"]
    )

    response = result.user_preferences

    if response == "delivery_agent":
        goto = "delivery_agent"
    elif response == "order_agent":
        goto = "order_agent"
    elif response == "info_agent":
        goto = "info_agent"
    else:
        goto = "info_agent"  # Default fallback
    return Command(
        goto=goto, update={"user_preferences": response}
    )



def user_order():
    """this function use to get user info"""
    pass

delivery_agent: Any = create_agent(
    model=llm,
    prompt=supervisor_prompt,
    tools=[user_order]
)


order_agent: Any = create_agent(
    model = llm,
    prompt = supervisor_prompt,
    tools = [user_order]
)


info_agent: Any = create_agent(
    model = llm,
    prompt = supervisor_prompt,
    tools = [user_order]
)


workflow = StateGraph(State)
workflow.add_node("router",router)
workflow.add_node("delivery_agent",delivery_agent)
workflow.add_node("order_agent",order_agent)
workflow.add_node("info_agent",info_agent)

workflow.add_edge(START, "router")

graph = workflow.compile()



