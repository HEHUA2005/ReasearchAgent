import os
from typing import List
from openai import AsyncOpenAI
from dotenv import load_dotenv
from logger_config import setup_logger

load_dotenv()


class ResearchAgent:
    """Research Agent that analyzes papers and extracts research ideas."""

    def __init__(self):
        """Initialize the ResearchAgent with OpenAI compatible client."""
        self.logger = setup_logger("research_agent")
        self.logger.info("Initializing ResearchAgent")

        base_url = os.getenv("BASE_URL")
        api_key = os.getenv("API_KEY", "your-api-key-here")
        self.llm_model = os.getenv("LLM_MODEL", "your-llm-model-here")

        self.logger.info(
            f"Configuration - Base URL: {base_url}, Model: {self.llm_model}"
        )

        if not api_key:
            self.logger.error("API_KEY environment variable is not set")
            raise ValueError("API_KEY environment variable is not set.")

        self.logger.info("Creating OpenAI client")
        self.client = AsyncOpenAI(base_url=base_url, api_key=api_key)
        self.logger.info("ResearchAgent initialized successfully")

        self.system_prompt = """你是一个专业的科研分析助手。你的任务是获取一些对于论文的分析, 从中提取出具体的科研想法和研究方向。

请按照以下要求分析论文内容：

1. **识别研究空白**：找出论文中提到但尚未充分探索的领域
2. **发现潜在方向**：识别可能的研究扩展和改进方向
3. **提取创新点**：总结可以进一步发展的技术或方法
4. **分析局限性**：从论文的局限性中发现新的研究机会

输出格式要求：
- 每个科研想法用一个简洁的标题概括
- 提供5-10句话的详细描述
- 说明为什么这个方向值得探索
- 按重要性和可行性排序

请确保提取的想法是：
- 具体可执行的研究方向
- 有明确的科学价值
- 当前可能缺少相关工作的领域
- 有潜在创新性和影响力的方向"""

    async def analyze_papers(self, papers_content: str) -> str:
        """
        Analyze research papers and extract research ideas.

        Args:
            papers_content: The content of research papers to analyze

        Returns:
            Extracted research ideas and directions
        """
        self.logger.info("Starting paper analysis")
        self.logger.debug(f"Input content length: {len(papers_content)} characters")

        try:
            self.logger.info(f"Sending request to LLM model: {self.llm_model}")
            response = await self.client.chat.completions.create(
                model=self.llm_model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {
                        "role": "user",
                        "content": f"请根据下面的请求完成任务：\n\n{papers_content}",
                    },
                ],
                temperature=0.7,
                max_tokens=2000,
            )

            result = response.choices[0].message.content
            self.logger.info("Paper analysis completed successfully")
            self.logger.debug(
                f"Response length: {len(result) if result else 0} characters"
            )
            return result

        except Exception as e:
            error_msg = f"分析论文时发生错误: {str(e)}"
            self.logger.error(f"Paper analysis failed: {str(e)}", exc_info=True)
            return error_msg

    async def invoke(self, message: str) -> str:
        """
        Main entry point for the agent.

        Args:
            message: Input message containing research papers content

        Returns:
            Extracted research ideas
        """
        self.logger.info("Agent invoke called")
        self.logger.debug(f"Message length: {len(message)} characters")

        result = await self.analyze_papers(message)

        self.logger.info("Agent invoke completed")
        return result
