import os
from typing import List
from a2a.types import AgentCapabilities, AgentSkill, AgentCard
from dotenv import load_dotenv

load_dotenv()
# Server Configuration
SERVER_HOST = os.getenv("RESEARCH_AGENT_HOST", "0.0.0.0")
SERVER_PORT = int(os.getenv("RESEARCH_AGENT_PORT", "8888"))
AGENT_URL = os.getenv("RESEARCH_AGENT_URL", f"http://localhost:{SERVER_PORT}/")


# Agent Skills Configuration
def get_agent_skills() -> List[AgentSkill]:
    """Define all research agent skills."""
    return [
        AgentSkill(
            id="research_paper_analysis",
            name="Research Paper Analysis",
            description="Analyze research papers and extract potential research ideas and directions",
            tags=[
                "research",
                "paper analysis",
                "scientific ideas",
                "literature review",
            ],
            examples=[
                "请分析这些机器学习论文并提取研究想法",
                "从这些计算机视觉论文中找出可能的研究方向",
                "分析自然语言处理领域的最新论文，提取科研灵感",
            ],
        ),
        AgentSkill(
            id="research_gap_identification",
            name="Research Gap Identification",
            description="Identify research gaps and unexplored areas from academic literature",
            tags=["research gaps", "unexplored areas", "scientific opportunities"],
            examples=[
                "识别深度学习领域的研究空白",
                "找出人工智能伦理方面缺少的工作",
                "发现跨学科研究的潜在机会",
            ],
        ),
    ]


def get_extended_skills() -> List[AgentSkill]:
    """Define extended skills for authenticated users."""
    base_skills = get_agent_skills()
    extended_skills = [
        AgentSkill(
            id="advanced_research_synthesis",
            name="Advanced Research Synthesis",
            description="Advanced synthesis of multiple research domains with detailed methodology suggestions",
            tags=[
                "research synthesis",
                "methodology",
                "advanced analysis",
                "cross-domain",
            ],
            examples=[
                "深度综合多个研究领域并提供详细的方法论建议",
                "跨领域研究机会的高级分析和实施路径",
                "基于大规模文献的系统性研究方向规划",
            ],
        ),
        AgentSkill(
            id="research_trend_prediction",
            name="Research Trend Prediction",
            description="Predict future research trends and emerging opportunities based on current literature",
            tags=[
                "trend prediction",
                "future research",
                "emerging opportunities",
                "forecasting",
            ],
            examples=[
                "预测人工智能领域的未来研究趋势",
                "基于当前文献预测新兴研究机会",
                "分析技术发展轨迹并预测研究热点",
            ],
        ),
    ]
    return base_skills + extended_skills


def get_public_agent_card() -> AgentCard:
    """Create the public agent card."""
    return AgentCard(
        name="Research Agent",
        description="专业的科研论文分析助手，能够从大量学术论文中提取具体的科研想法和研究方向",
        url=AGENT_URL,
        version="1.0.0",
        default_input_modes=["text"],
        default_output_modes=["text"],
        capabilities=AgentCapabilities(streaming=True),
        skills=get_agent_skills(),
        supports_authenticated_extended_card=True,
    )


def get_public_agent_card_json() -> dict:
    """Get the public agent card as a dictionary with snake_case fields."""
    card = get_public_agent_card()
    return card.model_dump(mode="json")
