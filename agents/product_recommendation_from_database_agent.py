from agents import Agent, function_tool
from infrastructure.utils.agents import global_product_recommendation_agent
from schemas.query_schema import ProductAgentContext, PriceRange
from infrastructure.db.database import get_db
from api.query.domain.models import ModelCatalog, ProductCatalog, TechnicalAspectValue
from api.query.application.query_service import QueryService
from typing import List, Optional
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

@function_tool
def fetch_products_by_category(
    category_id: int,
    price_range: Optional[PriceRange] = None,
    keywords: Optional[List[str]] = None,
) -> List[dict]:
    try:
        db = next(get_db())
        query_service = QueryService(db)
        return query_service.get_products_by_category(
            category_id=category_id,
            price_range=price_range,
            keywords=keywords
        )
    except Exception as e:
        return []

product_recommendation_from_db_agent = Agent[ProductAgentContext](
    name="ProductRecommendationFromDB",
    handoff_description="",
    tools=[fetch_products_by_category],
    handoffs=[global_product_recommendation_agent]
)



