"""
Orchestration agent for coordinating A2A (Agent-to-Agent) communication.
"""

from agents import Agent
from schemas.query_schema import ProductAgentContext
from infrastructure.utils.agents.follow_up_agent import follow_up_agent, fetch_quiz_questions_by_category
from infrastructure.utils.agents.global_product_recommendation_agent import (
    global_product_recommendation_agent,
)
from infrastructure.utils.agents.product_queries_agent import product_queries_agent
from infrastructure.utils.agents.product_recommendation_from_database_agent import product_recommendation_from_db_agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from agents import Agent, function_tool
from infrastructure.db.database import get_db
from api.query.application.query_service import QueryService

@function_tool
def fetch_categories() -> list[dict]:
    try:
        db = next(get_db())
        query_service = QueryService(db)
        categories = query_service.get_all_categories()
        return [{"id": cat.id, "name": cat.name} for cat in categories]
    except Exception:
        return []
    finally:
        db.close()

        

orchestration_agent = Agent[ProductAgentContext](
    name="TriageAgent",
    handoff_description="",
    tools=[fetch_categories,fetch_quiz_questions_by_category,follow_up_agent.as_tool(tool_name='FollowUpAgent',tool_description='Collects missing details for queries and ask follow-up question for contextif need')],
    handoffs=[
        product_queries_agent,
        product_recommendation_from_db_agent,
        global_product_recommendation_agent
    ]
)



