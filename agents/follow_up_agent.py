from agents import Agent
from agents import Agent, function_tool
from rpds import List
from infrastructure.db.database import get_db
from api.query.application.query_service import QueryService
from schemas.query_schema import ProductAgentContext
from infrastructure.utils.agents.product_recommendation_from_database_agent import product_recommendation_from_db_agent
from infrastructure.utils.agents.product_queries_agent import product_queries_agent
from infrastructure.utils.agents.global_product_recommendation_agent import global_product_recommendation_agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX



@function_tool
def fetch_quiz_questions_by_category(category_id: int)->str:
    try:
        db = next(get_db())
        query_service = QueryService(db)
        question= query_service.get_quiz_question(category_id)
        print ("------------------------------------",question)
        return question
    except Exception as e:
        print(f"Error fetching quiz questions tool: {e}")
        return []




follow_up_agent = Agent[ProductAgentContext](
    name="FollowUpAgent",
    handoff_description="Collects missing details for queries and ask follow-up question for context if need",
    instructions="",
    handoffs=[
        product_queries_agent,
        product_recommendation_from_db_agent,
        global_product_recommendation_agent
    ]
)



