from state import AgentState
from llm import llm


def classify_query(state: AgentState):

    prompt = f"""
    Classify the customer query into one category:

    technical - Login, password, application errors
    billing - Payment, refund, subscription
    general - Other customer questions

    Return only the category name.

    Query: {state['query']}
    """

    result = llm.invoke(prompt)

    category = result.content.strip().lower()

    if category not in [
        "technical", "billing", "general"
    ]:
        category = "general"

    return {"category": category}


def technical_agent(state: AgentState):

    prompt = f"""
    You are a technical support agent.
    Provide simple troubleshooting steps.

    Query: {state['query']}
    """

    result = llm.invoke(prompt)

    return {"response": result.content}


def billing_agent(state: AgentState):

    prompt = f"""
    You are a billing support agent.
    Help with payments and refunds.
    Do not invent company policies.

    Query: {state['query']}
    """

    result = llm.invoke(prompt)

    return {"response": result.content}


def general_agent(state: AgentState):

    prompt = f"""
    You are a customer support assistant.
    Answer the question clearly.
    Do not invent company-specific information.

    Query: {state['query']}
    """

    result = llm.invoke(prompt)

    return {"response": result.content}