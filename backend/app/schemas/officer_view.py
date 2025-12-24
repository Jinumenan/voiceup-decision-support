from pydantic import BaseModel

class OfficerView(BaseModel):
    priority_level: int
    risk_category: str
    recommended_action_time: str
    context_summary: str
    explanation: list[str]
