# Research Agent

A specialized AI agent built with the A2A SDK that analyzes research papers and extracts concrete research ideas and directions.

## Features

- **Paper Analysis**: Analyze large volumes of research papers to extract research ideas
- **Research Gap Identification**: Identify unexplored areas and research opportunities
- **Idea Extraction**: Generate specific, actionable research directions
- **A2A SDK Integration**: Full compatibility with Agent-to-Agent communication protocol
- **OpenAI Compatible**: Works with any OpenAI-compatible API (OpenAI, Ollama, etc.)

## Quick Start

### 1. Environment Setup

Copy and configure the environment variables:

```bash
cp .env.example .env
```

Edit `.env` with your OpenAI-compatible API settings:

```env
# OpenAI Compatible API Configuration
OPENAI_BASE_URL=http://localhost:11434/v1  # For Ollama
OPENAI_API_KEY=your-api-key-here

# ResearchAgent Server Configuration
RESEARCH_AGENT_HOST=0.0.0.0
RESEARCH_AGENT_PORT=8888
RESEARCH_AGENT_URL=http://localhost:8888/
```

### 2. Installation

Install dependencies using pip:

```bash
pip install -e .
```

Or using uv (recommended):

```bash
uv pip install -e .
```

### 3. Running the Agent

Start the Research Agent server:

```bash
python __main__.py
```

The server will start on `http://localhost:8888` by default.

### 4. Testing the Agent

Run the test client to verify functionality:

```bash
python test_client.py
```

## API Endpoints

- **Public Agent Card**: `GET /.well-known/agent.json`
- **Extended Agent Card**: `GET /agent/authenticatedExtendedCard`
- **Send Message**: `POST /agent/message`
- **Send Streaming Message**: `POST /agent/message/streaming`

## Agent Skills

### Public Skills

1. **Research Paper Analysis**
   - Analyze research papers and extract potential research ideas
   - Tags: research, paper analysis, scientific ideas, literature review

2. **Research Gap Identification**
   - Identify research gaps and unexplored areas from academic literature
   - Tags: research gaps, unexplored areas, scientific opportunities

### Extended Skills (Authenticated)

1. **Advanced Research Synthesis**
   - Advanced synthesis of multiple research domains with detailed methodology suggestions
   - Tags: research synthesis, methodology, advanced analysis, cross-domain

2. **Research Trend Prediction**
   - Predict future research trends and emerging opportunities based on current literature
   - Tags: trend prediction, future research, emerging opportunities, forecasting

## Usage Examples

### Basic Paper Analysis

Send a message with research paper content:

```python
import asyncio
from a2a.client import A2AClient, A2ACardResolver

async def analyze_papers():
    # Initialize client
    resolver = A2ACardResolver(base_url="http://localhost:8888")
    card = await resolver.get_agent_card()
    client = A2AClient(agent_card=card)
    
    # Send papers for analysis
    papers_content = """
    论文1: "Attention Is All You Need" - Transformer架构
    摘要: 本文提出了Transformer模型，完全基于注意力机制...
    局限性: 对于非常长的序列，计算复杂度仍然很高。
    """
    
    response = await client.send_message({
        'message': {
            'role': 'user',
            'parts': [{'kind': 'text', 'text': papers_content}]
        }
    })
    
    print(response.content)

asyncio.run(analyze_papers())
```

## Architecture

The Research Agent follows the A2A SDK architecture pattern:

- **ResearchAgent**: Core LLM integration with OpenAI-compatible API
- **ResearchAgentExecutor**: A2A SDK executor implementation
- **Config**: Agent cards and skills configuration
- **Main**: Server application entry point

## Configuration

### Environment Variables

- `OPENAI_BASE_URL`: Base URL for OpenAI-compatible API
- `OPENAI_API_KEY`: API key for authentication
- `RESEARCH_AGENT_HOST`: Server host (default: 0.0.0.0)
- `RESEARCH_AGENT_PORT`: Server port (default: 8888)
- `RESEARCH_AGENT_URL`: Public agent URL

### LLM Configuration

The agent uses a specialized system prompt optimized for research paper analysis:

- Identifies research gaps
- Discovers potential directions
- Extracts innovation points
- Analyzes limitations for new opportunities

## Development

### Project Structure

```
research-agent/
├── __main__.py              # Server entry point
├── research_agent.py        # Core agent implementation
├── research_agent_executor.py # A2A executor
├── config.py               # Agent configuration
├── test_client.py          # Test client
├── pyproject.toml          # Dependencies
├── .env                    # Environment variables
└── README.md              # This file
```

### Dependencies

- `a2a-sdk[http-server]`: A2A SDK framework
- `openai`: OpenAI-compatible API client
- `python-dotenv`: Environment variable management
- `uvicorn`: ASGI server
- `pydantic`: Data validation

## License

This project is licensed under the MIT License.