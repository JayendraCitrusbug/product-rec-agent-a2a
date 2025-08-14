"""
Agent manager for coordinating the A2A system.
"""

import uuid
from typing import Any, Dict, Optional
from agents import Agent, Runner, SQLiteSession

from infrastructure.settings import get_settings
from infrastructure.response_handler import create_error_response, create_success_response

# Import agents (these will be moved to utils/agents directory)
from infrastructure.utils.agents.follow_up_agent import follow_up_agent
from infrastructure.utils.agents.global_product_recommendation_agent import (
    global_product_recommendation_agent,
)
from infrastructure.utils.agents.orchestration_agent import orchestration_agent
from infrastructure.utils.agents.product_queries_agent import product_queries_agent


class AgentManager:
    """
    Manager class for coordinating A2A agent communication.
    """

    def __init__(self):
        self.settings = get_settings()
        self.orchestration_agent = orchestration_agent
        self.active_sessions: Dict[str, SQLiteSession] = {}

        # Register all agents for health checks
        self.agents = {
            "global_product_recommendation": global_product_recommendation_agent,
            "product_queries": product_queries_agent,
            "orchestration": orchestration_agent,
            "follow_up": follow_up_agent,
        }

    def _get_or_create_session(
        self, session_id: Optional[str] = None
    ) -> tuple[str, SQLiteSession]:
        """
        Get existing session or create a new one.

        Args:
            session_id: Optional session ID. If None, creates a new session.

        Returns:
            Tuple of (session_id, session_object)
        """
        session_id = session_id or str(uuid.uuid4())
        session = SQLiteSession(session_id, "conversations.db")
        return session_id, session

    async def process_query(self, user_query: str, session_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a user query through the A2A system.

        Args:
            user_query: The user's query
            session_id: Optional session ID

        Returns:
            Standardized response with orchestration result
        """
        try:
            current_session_id, session = self._get_or_create_session(session_id)
            result = await Runner.run(self.orchestration_agent, user_query, session=session)      

            response_data = {
                "response": result.final_output,
                "session_id": current_session_id,
            }

            return create_success_response(
                message="Query processed successfully",
                data=response_data,
            )

        except Exception as e:
            return create_error_response(
                message="Failed to process query",
                error={"type": type(e).__name__, "message": str(e)},
            )

    def get_system_info(self) -> Dict[str, Any]:
        """
        Get system information.

        Returns:
            System information dictionary
        """
        try:
            system_info = {
                "service_name": self.settings.app_name,
                "version": self.settings.app_version,
                "model": self.settings.openai_model,
                "agent_config": {
                    "temperature": self.settings.agent_temperature,
                    "max_tokens": self.settings.agent_max_tokens,
                },
                "registered_agents": list(self.agents.keys()),
                "total_agents": len(self.agents),
            }

            return system_info

        except Exception as e:
            return {
                "error": f"Failed to get system information: {str(e)}",
                "service_name": self.settings.app_name,
                "version": self.settings.app_version,
            }


agent_manager = AgentManager()



