import uvicorn

from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from config import (
    SERVER_HOST,
    SERVER_PORT,
    get_public_agent_card,
)
from agent_executor import ResearchAgentExecutor
from logger_config import setup_logger


if __name__ == "__main__":
    # Setup logging
    logger = setup_logger("research_agent_server")
    logger.info("=== Research Agent Server Starting ===")

    try:
        logger.info("Initializing agent card configuration")
        public_agent_card = get_public_agent_card()
        logger.info(
            f"Agent card initialized: {public_agent_card.name} v{public_agent_card.version}"
        )

        # Create request handler with ResearchAgentExecutor
        logger.info("Creating request handler and agent executor")
        request_handler = DefaultRequestHandler(
            agent_executor=ResearchAgentExecutor(),
            task_store=InMemoryTaskStore(),
        )
        logger.info("Request handler created successfully")

        # Create A2A Starlette application
        logger.info("Creating A2A Starlette application")
        server = A2AStarletteApplication(
            agent_card=public_agent_card,
            http_handler=request_handler,
        )
        logger.info("A2A Starlette application created successfully")

        logger.info(f"Starting Research Agent server on {SERVER_HOST}:{SERVER_PORT}")
        logger.info(f"Agent URL: {public_agent_card.url}")
        logger.info("Available endpoints:")
        logger.info(
            f"  - Public agent card: {public_agent_card.url}.well-known/agent-card.json"
        )

        print(f"Starting Research Agent server on {SERVER_HOST}:{SERVER_PORT}")
        print(f"Agent URL: {public_agent_card.url}")
        print("Available endpoints:")
        print(
            f"  - Public agent card: {public_agent_card.url}.well-known/agent-card.json"
        )

        # Run the server
        logger.info("Starting uvicorn server")
        uvicorn.run(server.build(), host=SERVER_HOST, port=SERVER_PORT)

    except Exception as e:
        logger.error(f"Failed to start server: {str(e)}", exc_info=True)
        raise
