from agents import Agent
from schemas.query_schema import ProductAgentContext
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

global_product_recommendation_agent = Agent[ProductAgentContext](
    name="GlobalProductRecommendationAgent",
    handoff_description="Suggests best options when no category match is found",
)



