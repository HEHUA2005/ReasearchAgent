import logging
import asyncio
from typing import Any
from uuid import uuid4

import httpx

from a2a.client import A2ACardResolver, A2AClient
from a2a.types import (
    AgentCard,
    MessageSendParams,
    SendMessageRequest,
    SendStreamingMessageRequest,
)
from logger_config import setup_logger


async def main() -> None:
    """Test client for ResearchAgent."""
    PUBLIC_AGENT_CARD_PATH = "/.well-known/agent.json"
    EXTENDED_AGENT_CARD_PATH = "/agent/authenticatedExtendedCard"

    # Configure logging to show INFO level messages
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    # Setup our custom logger
    test_logger = setup_logger("research_agent_test_client")
    test_logger.info("=== Starting Research Agent Test Client ===")

    base_url = "http://localhost:8888"
    test_logger.info(f"Target server URL: {base_url}")

    async with httpx.AsyncClient() as httpx_client:
        test_logger.info("HTTP client created")

        # Initialize A2ACardResolver
        test_logger.info("Initializing A2ACardResolver")
        resolver = A2ACardResolver(
            httpx_client=httpx_client,
            base_url=base_url,
        )

        # Fetch Public Agent Card and Initialize Client
        final_agent_card_to_use: AgentCard | None = None

        try:
            test_logger.info("Attempting to fetch public agent card")
            logger.info(
                f"Attempting to fetch public agent card from: {base_url}{PUBLIC_AGENT_CARD_PATH}"
            )
            _public_card = await resolver.get_agent_card()
            test_logger.info("Successfully fetched public agent card")
            logger.info("Successfully fetched public agent card:")
            logger.info(_public_card.model_dump_json(indent=2, exclude_none=True))
            final_agent_card_to_use = _public_card
            logger.info(
                "\nUsing PUBLIC agent card for client initialization (default)."
            )

            if _public_card.supports_authenticated_extended_card:
                try:
                    logger.info(
                        f"\nPublic card supports authenticated extended card. Attempting to fetch from: {base_url}{EXTENDED_AGENT_CARD_PATH}"
                    )
                    auth_headers_dict = {"Authorization": "Bearer research-agent-token"}
                    _extended_card = await resolver.get_agent_card(
                        relative_card_path=EXTENDED_AGENT_CARD_PATH,
                        http_kwargs={"headers": auth_headers_dict},
                    )
                    logger.info(
                        "Successfully fetched authenticated extended agent card:"
                    )
                    logger.info(
                        _extended_card.model_dump_json(indent=2, exclude_none=True)
                    )
                    final_agent_card_to_use = _extended_card
                    logger.info(
                        "\nUsing AUTHENTICATED EXTENDED agent card for client initialization."
                    )
                except Exception as e_extended:
                    logger.warning(
                        f"Failed to fetch extended agent card: {e_extended}. Will proceed with public card.",
                        exc_info=True,
                    )
            else:
                logger.info(
                    "\nPublic card does not indicate support for an extended card. Using public card."
                )

        except Exception as e:
            logger.error(
                f"Critical error fetching public agent card: {e}", exc_info=True
            )
            raise RuntimeError(
                "Failed to fetch the public agent card. Cannot continue."
            ) from e

        # Initialize A2A Client
        test_logger.info("Initializing A2A Client")
        client = A2AClient(
            httpx_client=httpx_client, agent_card=final_agent_card_to_use
        )
        test_logger.info("A2AClient initialized successfully")
        logger.info("A2AClient initialized.")

        # Test message with sample research paper content
        sample_papers_content = """
        论文1: "Attention Is All You Need" - Transformer架构
        摘要: 本文提出了Transformer模型，完全基于注意力机制，避免了循环和卷积。在机器翻译任务上取得了SOTA结果。
        局限性: 对于非常长的序列，计算复杂度仍然很高。

        论文2: "BERT: Pre-training of Deep Bidirectional Transformers"
        摘要: 通过双向Transformer的预训练，BERT在多个NLP任务上取得了显著改进。
        局限性: 预训练成本高，对计算资源要求大。

        论文3: "GPT-3: Language Models are Few-Shot Learners"
        摘要: 展示了大规模语言模型在少样本学习方面的能力。
        局限性: 模型规模巨大，推理成本高，存在偏见和幻觉问题。
        """

        send_message_payload: dict[str, Any] = {
            "message": {
                "role": "user",
                "parts": [{"kind": "text", "text": sample_papers_content}],
                "message_id": uuid4().hex,
            },
        }

        # Test regular message sending
        test_logger.info("=== Testing Regular Message Sending ===")
        logger.info("\n=== Testing Regular Message Sending ===")
        request = SendMessageRequest(
            id=str(uuid4()), params=MessageSendParams(**send_message_payload)
        )
        test_logger.info(f"Sending regular message request with ID: {request.id}")

        response = await client.send_message(request)
        test_logger.info("Regular message sent successfully")
        print("Regular Response:")
        print(response.model_dump(mode="json", exclude_none=True))

        # Test streaming message sending
        test_logger.info("=== Testing Streaming Message Sending ===")
        logger.info("\n=== Testing Streaming Message Sending ===")
        streaming_request = SendStreamingMessageRequest(
            id=str(uuid4()), params=MessageSendParams(**send_message_payload)
        )
        test_logger.info(
            f"Sending streaming message request with ID: {streaming_request.id}"
        )

        stream_response = client.send_message_streaming(streaming_request)
        print("Streaming Response:")
        chunk_count = 0
        async for chunk in stream_response:
            chunk_count += 1
            print(chunk.model_dump(mode="json", exclude_none=True))
        test_logger.info(f"Streaming message completed with {chunk_count} chunks")

        test_logger.info("=== Test Client Execution Completed ===")


if __name__ == "__main__":
    asyncio.run(main())
