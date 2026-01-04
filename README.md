# MCP Agents Project

A comprehensive multi-agent system built with Model Context Protocol (MCP) and OpenAI Agents SDK, featuring autonomous trading agents, research capabilities, and MCP server integration.

## 🚀 Features

### MCP Server Integration
- **Fetch MCP**: Web page fetching and content extraction
- **Memory MCP**: Persistent knowledge graph for entity storage
- **Brave Search MCP**: Web search capabilities
- **Accounts MCP**: Custom account management server
- **Market Data MCP**: Real-time and historical market data

### Autonomous Trading System
- **Multi-Agent Traders**: Multiple autonomous trading agents with different strategies
- **Research Agent**: Financial research and analysis capabilities
- **Portfolio Management**: Account tracking, holdings, and transaction history
- **Real-time Dashboard**: Gradio-based web interface for monitoring traders

### Key Capabilities
- **MCP Protocol**: Full integration with Model Context Protocol
- **Agent Orchestration**: Coordinated multi-agent workflows
- **Persistent Memory**: Knowledge graph for long-term information storage
- **Market Integration**: Real-time and end-of-day market data

## 📋 Prerequisites

- Python 3.10 or higher
- Node.js and npm (for JavaScript-based MCP servers)
- `uv` package manager (for Python MCP servers)
- OpenAI API key (required)
- Optional API keys:
  - Brave Search API key (for web search)
  - Polygon API key (for market data)
  - Push notification service keys

## 🛠️ Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd mcp_agents_project
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install Node.js dependencies (for MCP servers):**
```bash
# Ensure Node.js is installed
node --version
npm --version
```

5. **Install uv (for Python MCP servers):**
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or via pip
pip install uv
```

6. **Configure environment variables:**
Create a `.env` file in the project root:
```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional - for web search
BRAVE_API_KEY=your_brave_api_key_here

# Optional - for market data
POLYGON_API_KEY=your_polygon_api_key_here
POLYGON_PLAN=free  # Options: free, paid, realtime

# Optional - for multi-model support
DEEPSEEK_API_KEY=your_deepseek_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
GROK_API_KEY=your_grok_api_key_here
OPENROUTER_API_KEY=your_openrouter_api_key_here

# Trading system settings
RUN_EVERY_N_MINUTES=60
RUN_EVEN_WHEN_MARKET_IS_CLOSED=false
USE_MANY_MODELS=false
```

## 🎯 Usage

### MCP Server Demos

#### Fetch MCP Server
```bash
python main.py fetch
```

#### Memory MCP Server
```bash
python main.py memory
```

#### Brave Search MCP Server
```bash
python main.py brave
```

#### Run All Demos
```bash
python main.py all
```

### Trading System

#### Start Trading Dashboard
```bash
python app.py
```

This launches a Gradio web interface showing:
- Real-time portfolio values
- Holdings and transactions
- Trading activity logs
- Performance charts

#### Run Trading Floor (Background)
```bash
python -m src.services.trading_floor
```

### Accounts MCP Server

Run the accounts server:
```bash
uv run src/servers/accounts_server.py
```

Or use it programmatically:
```python
from src.servers.accounts_server import create_accounts_server

server = create_accounts_server()
# Use with agents...
```

## 📁 Project Structure

```
mcp_agents_project/
├── src/
│   ├── agents/              # Agent definitions
│   │   ├── mcp_agents.py    # MCP agent creation utilities
│   │   └── __init__.py
│   ├── servers/            # MCP server implementations
│   │   ├── accounts_server.py
│   │   └── __init__.py
│   ├── services/           # Business logic services
│   │   ├── traders.py      # Trader agent implementation
│   │   ├── trading_floor.py # Trading floor orchestration
│   │   └── __init__.py
│   ├── models/             # Data models
│   │   ├── accounts.py     # Account management
│   │   ├── market.py       # Market data
│   │   ├── database.py     # Database operations
│   │   └── ...
│   └── utils/              # Utilities
│       ├── accounts_client.py
│       └── __init__.py
├── config/                 # Configuration
├── main.py                 # CLI entry point
├── app.py                  # Web UI entry point
├── requirements.txt
└── README.md
```

## 🔧 MCP Servers

### Built-in Servers

1. **Accounts Server** (`src/servers/accounts_server.py`)
   - Account balance and holdings
   - Buy/sell shares
   - Strategy management

2. **Market Server** (`src/models/market_server.py`)
   - Real-time and historical market data
   - Stock price queries

### External MCP Servers

The project integrates with several external MCP servers:

- **Fetch**: `uvx mcp-server-fetch` - Web page fetching
- **Memory**: `npx mcp-memory-libsql` - Knowledge graph storage
- **Brave Search**: `npx @modelcontextprotocol/server-brave-search` - Web search
- **Polygon Market Data**: `uvx mcp_polygon` - Financial data

## 💡 Use Cases

### Financial Research
- Market analysis and research
- Stock price tracking
- News aggregation
- Investment opportunity identification

### Autonomous Trading
- Multi-agent trading simulation
- Portfolio management
- Strategy execution
- Performance tracking

### Knowledge Management
- Persistent entity storage
- Relationship tracking
- Information recall
- Collaborative knowledge sharing

## ⚠️ Important Notes

### Windows Users
MCP servers may have issues on Windows. Consider using WSL (Windows Subsystem for Linux) for best compatibility.

### API Costs
- OpenAI API: Pay-per-use based on model and tokens
- Brave Search: Free tier available
- Polygon: Free tier for end-of-day data, paid for real-time

### Market Hours
The trading system respects market hours by default. Set `RUN_EVEN_WHEN_MARKET_IS_CLOSED=true` to run 24/7.

## 🐛 Troubleshooting

### MCP Server Connection Issues
- Ensure `uv` and `npx` are installed and in PATH
- Check that required API keys are set in `.env`
- Verify Node.js version (v18+ recommended)

### Database Issues
- Database files are created automatically
- Check file permissions in the project directory
- Ensure SQLite is available (included with Python)

### Import Errors
- Make sure you're running from the project root
- Verify virtual environment is activated
- Check that all dependencies are installed

## 📚 Documentation

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
- [MCP Servers Directory](https://github.com/modelcontextprotocol/servers)

## 🤝 Contributing

This is a portfolio project. Feel free to fork and modify for your own use.

## 📄 License

This project is for educational and portfolio purposes.

## 🙏 Acknowledgments

Built with OpenAI Agents SDK and Model Context Protocol. Inspired by autonomous agent patterns and financial trading systems.

