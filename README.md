# Voice ADK Agent

An AI-powered voice agent built with Google ADK (Agent Development Kit) that researches AI news for NASDAQ-listed companies, enriches findings with financial data, and generates podcast audio content.

## Overview

This project demonstrates the evolution of a voice agent system, progressing from simple implementations to a sophisticated multi-agent orchestration system. The latest version (`app_07`) is a complete AI news podcast producer that:

- 🔍 Researches the latest AI news for NASDAQ-listed US companies
- 📊 Enriches news with real-time financial context (stock prices, market changes)
- 📝 Compiles structured research reports in Markdown format
- 🎙️ Generates multi-speaker podcast audio using Google's Gemini TTS
- ✅ Enforces data quality through source whitelisting and freshness filters

## Project Structure

```
voice-adk-agent/
├── app_01/          # Simple voice agent (initial implementation)
├── app_02/          # Enhanced agent with additional features
├── app_04/          # Agent configuration (YAML-based)
├── app_05/          # Intermediate agent version
├── app_06/          # Interactive AI news analyst with financial context
├── app_07/          # Full podcast production pipeline (latest)
│   ├── agent.py              # Root agent orchestrator
│   ├── model.py              # Pydantic data models (AINewsReport, NewsStory)
│   ├── sub_agents/
│   │   └── podcast_gen_agent.py  # Podcast audio generation agent
│   └── tools/
│       ├── research.py       # Research and financial data tools
│       ├── audio_gen.py      # Audio generation using Gemini TTS
│       └── guadrails.py      # Data quality callbacks (source filtering, freshness)
├── ai_output/       # Generated reports and audio files
├── pyproject.toml   # Project dependencies and configuration
└── README.md
```

## Features

### App 07 - AI News Podcast Producer (Latest)

The most advanced implementation includes:

1. **Intelligent News Research**
   - Searches for AI news specifically about NASDAQ-listed companies
   - Filters sources through a whitelist (TechCrunch, VentureBeat, The Verge, etc.)
   - Enforces data freshness (last week's news)

2. **Financial Context Enrichment**
   - Automatically extracts company tickers from news
   - Fetches real-time stock prices and market changes using `yfinance`
   - Gracefully handles missing data without halting the process

3. **Structured Reporting**
   - Generates well-formatted Markdown reports
   - Includes data sourcing notes and process logs
   - Uses Pydantic models for type-safe data structures

4. **Multi-Speaker Podcast Generation**
   - Converts research reports into conversational podcast scripts
   - Features two hosts: 'Joe' (enthusiastic) and 'Jane' (analytical)
   - Generates high-quality audio using Gemini's multi-speaker TTS
   - Saves output as WAV files

5. **Resilient Error Handling**
   - Continues processing even if individual data points fail
   - Uses placeholder values for missing information
   - Ensures final deliverables are always produced

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for fast Python package management.

### Prerequisites

- Python 3.10 or higher
- Google ADK credentials configured
- Google Gemini API access

### Install Dependencies

```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync
```

### Add New Dependencies

```bash
uv add <package-name>
```

### Run Python Scripts

```bash
# Activate the virtual environment
source .venv/bin/activate

# Or use uv run (no activation needed)
uv run python your_script.py
```

## Usage

### Running the Latest Agent (App 07)

```python
from app_07.agent import root_agent

# The agent will automatically:
# 1. Research AI news for NASDAQ companies
# 2. Enrich with financial data
# 3. Save a markdown report to ai_output/ai_research_report.md
# 4. Generate podcast audio to ai_output/ai_today_podcast.wav

response = root_agent.run("Research the latest AI news for NASDAQ companies")
```

### Agent Workflow

1. **Acknowledgment**: Agent confirms the task
2. **Search**: Finds relevant AI news from whitelisted sources
3. **Extract**: Identifies companies and stock tickers
4. **Enrich**: Fetches financial data for identified tickers
5. **Structure**: Organizes data using `AINewsReport` schema
6. **Save**: Writes formatted Markdown report
7. **Script**: Creates conversational podcast script
8. **Generate**: Produces multi-speaker audio file
9. **Confirm**: Reports completion to user

## Key Components

### Data Models (`app_07/model.py`)

- `NewsStory`: Individual news item with company, ticker, summary, financial context
- `AINewsReport`: Complete report structure with title, summary, and story list

### Tools (`app_07/tools/`)

- **research.py**: 
  - `get_financial_context()`: Fetches stock data via yfinance
  - `save_news_to_markdown()`: Saves reports to Markdown files

- **audio_gen.py**:
  - `generate_podcast_audio()`: Converts scripts to multi-speaker audio using Gemini TTS

- **guadrails.py**:
  - `filter_news_sources_callback()`: Enforces source whitelisting
  - `enforce_data_freshness_callback()`: Adds time filters to searches
  - `inject_process_log_after_search()`: Tracks data sourcing actions

### Sub-Agents (`app_07/sub_agents/`)

- **podcast_gen_agent.py**: Specialized agent for audio generation from scripts

## Output

Generated files are saved to the `ai_output/` directory:

- `ai_research_report.md`: Structured research report in Markdown
- `ai_today_podcast.wav`: Multi-speaker podcast audio file

## Dependencies

- `google-adk>=1.15.0`: Google Agent Development Kit
- `yfinance>=0.2.66`: Financial data retrieval
- `pydantic`: Data validation and modeling

## Quick Commands

- `uv sync` - Install all dependencies from pyproject.toml
- `uv add <package>` - Add a new dependency
- `uv remove <package>` - Remove a dependency
- `uv run <command>` - Run a command in the virtual environment
- `uv pip list` - List installed packages

## Development Notes

- The project shows progressive complexity from `app_01` (simple agent) to `app_07` (full pipeline)
- Each app directory represents an iteration/version of the agent
- Callbacks are used extensively for data quality enforcement
- The system is designed to be resilient to partial failures

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]
