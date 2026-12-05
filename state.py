from typing import TypedDict

class AgentState(TypedDict):
    query: str,
    category : str,
    response : str