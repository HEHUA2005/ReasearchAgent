from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.utils import new_agent_text_message
from research_agent import ResearchAgent
from logger_config import setup_logger


class ResearchAgentExecutor(AgentExecutor):
    """ResearchAgent Executor Implementation for A2A SDK."""

    def __init__(self):
        """Initialize the ResearchAgentExecutor."""
        self.logger = setup_logger("research_agent_executor")
        self.logger.info("Initializing ResearchAgentExecutor")
        self.agent = ResearchAgent()
        self.logger.info("ResearchAgentExecutor initialized successfully")

    async def execute(
        self,
        context: RequestContext,
        event_queue: EventQueue,
    ) -> None:
        """
        Execute the research agent with the given context.

        Args:
            context: The request context containing the message
            event_queue: Event queue for sending responses
        """
        self.logger.info(
            f"Starting request execution - Context ID: {context.context_id}, Task ID: {context.task_id}"
        )

        msg = context.message
        text_content = []

        # Process message parts
        if msg and hasattr(msg, "parts"):
            self.logger.debug(f"Processing message with {len(msg.parts)} parts")
            for part in msg.parts:
                # Handle text parts
                if hasattr(part.root, "kind") and part.root.kind == "text":
                    text_content.append(part.root.text)
                    self.logger.debug(
                        f"Added text part with length: {len(part.root.text)}"
                    )

        combined_text = " ".join(text_content) if text_content else ""

        # If no message content found, use a default prompt
        if not combined_text.strip():
            combined_text = "请提供需要分析的论文内容"
            self.logger.warning("No message content found, using default prompt")
        else:
            self.logger.info(
                f"Combined text content length: {len(combined_text)} characters"
            )

        print("++++++++++++++++++++++++++++=")
        print(combined_text)
        print("++++++++++++++++++++++++++++=")

        try:
            # Process the message with the research agent
            self.logger.info("Invoking research agent")
            result = await self.agent.invoke(combined_text)
            self.logger.info("Research agent processing completed")

            # Send the result back through the event queue
            self.logger.info("Sending result to event queue")
            await event_queue.enqueue_event(
                new_agent_text_message(result, context.context_id, context.task_id)
            )
            self.logger.info("Request execution completed successfully")

        except Exception as e:
            self.logger.error(
                f"Error during request execution: {str(e)}", exc_info=True
            )
            error_result = f"处理请求时发生错误: {str(e)}"
            await event_queue.enqueue_event(
                new_agent_text_message(
                    error_result, context.context_id, context.task_id
                )
            )

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        """
        Cancel the current execution.

        Args:
            context: The request context
            event_queue: Event queue for sending responses
        """
        self.logger.info(
            f"Cancelling request - Context ID: {context.context_id}, Task ID: {context.task_id}"
        )
        cancel_message = "研究分析任务已取消"
        await event_queue.enqueue_event(
            new_agent_text_message(cancel_message, context.context_id, context.task_id)
        )
        self.logger.info("Request cancellation completed")
