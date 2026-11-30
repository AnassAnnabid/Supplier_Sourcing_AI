# Supplier Sourcing AI - SENDIT Morocco

An intelligent, agentic AI platform for automated supplier discovery, evaluation, and procurement workflow automation.

## 🌟 Features

- **Autonomous Supplier Discovery**: AI agents automatically search and discover suppliers worldwide
- **Intelligent Evaluation**: Multi-criteria scoring system with configurable weights
- **Professional RFQ Generation**: Automatic generation of professional Request for Quotation emails
- **Terminal-Based Interface**: Beautiful CLI experience with Rich UI components
- **Multi-Agent Architecture**: LangGraph-powered agent orchestration
- **Structured Data Management**: SQLite database with SQLAlchemy ORM

## 🛠️ Technology Stack

- **Language**: Python 3.11+
- **LLM**: Anthropic Claude (via official SDK)
- **Agent Framework**: LangGraph + LangChain
- **Web Search**: Tavily Search API
- **Web Scraping**: Firecrawl API + BeautifulSoup
- **Database**: SQLite (PostgreSQL-ready)
- **CLI**: Rich + Questionary

## 📋 Prerequisites

- Python 3.11 or higher
- Anthropic API key (Claude)
- Tavily API key (web search)
- Firecrawl API key (web scraping)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd supplier_sourcing_ai
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy the example environment file
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Edit .env and add your API keys
```

Required API keys:
- `ANTHROPIC_API_KEY`: Get from https://console.anthropic.com/
- `TAVILY_API_KEY`: Get from https://tavily.com/
- `FIRECRAWL_API_KEY`: Get from https://firecrawl.dev/

### 5. Initialize Database

The database will be automatically initialized on first run.

## 💻 Usage

### Start the Application

```bash
python main.py
```

### Main Menu Options

1. **Start a New Sourcing Request**
   - Enter product details and requirements
   - AI agents automatically discover and evaluate suppliers
   - Review ranked supplier recommendations
   - Generate professional RFQ emails

2. **View Previous Sourcing Requests**
   - Browse historical sourcing sessions
   - Review past supplier evaluations
   - Export comparison reports

3. **View Supplier Database**
   - Browse all discovered suppliers
   - Filter by country, product, or score
   - View detailed supplier profiles

4. **Exit**

## 🤖 Agent Workflow

The platform uses 6 specialized AI agents:

1. **Requirement Analysis Agent**: Analyzes and normalizes purchasing requirements
2. **Supplier Discovery Agent**: Searches the web for potential suppliers
3. **Supplier Enrichment Agent**: Extracts detailed information from supplier websites
4. **Supplier Evaluation Agent**: Scores suppliers using weighted criteria
5. **Supplier Recommendation Agent**: Ranks and compares all suppliers
6. **RFQ Generation Agent**: Creates professional quotation request emails

## 📊 Evaluation Criteria

Suppliers are evaluated using configurable weights:

- **Price Competitiveness**: 25%
- **Product Quality**: 25%
- **Delivery Time**: 15%
- **MOQ Compatibility**: 10%
- **Reliability**: 15%
- **Geographic Suitability**: 10%

Configure weights in `.env` file.

## 📁 Project Structure

```
supplier_sourcing_ai/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment configuration template
├── README.md              # This file
├── config/                # Configuration management
├── agents/                # AI agent implementations
├── graph/                 # LangGraph workflow orchestration
├── tools/                 # External API integrations
├── models/                # Database models and schemas
├── services/              # Business logic layer
├── cli/                   # Terminal interface components
├── exports/               # Export directory for reports
└── tests/                 # Unit and integration tests
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_agents.py
```

## 📤 Exporting Results

Export supplier comparisons in multiple formats:

- **CSV**: Tabular data for Excel/Google Sheets
- **JSON**: Structured data for integration
- **TXT**: Human-readable reports

Exports are saved to the `exports/` directory.

## 🔒 Security Notes

- Never commit `.env` file containing API keys
- API keys are loaded from environment variables only
- No automatic email sending (RFQs are drafts only)
- All web scraping respects robots.txt and rate limits

## 🛣️ Roadmap

- [ ] Phase 1: Project setup ✅
- [ ] Phase 2: Claude API integration
- [ ] Phase 3: Tavily supplier discovery
- [ ] Phase 4: Supplier enrichment
- [ ] Phase 5: LangGraph orchestration
- [ ] Phase 6: Evaluation and ranking
- [ ] Phase 7: RFQ generation
- [ ] Phase 8: Terminal interface
- [ ] Phase 9: Testing and documentation

## 📝 License

Proprietary - SENDIT Morocco

## 🤝 Support

For questions or issues, contact: contact@sendit.ma

---

**Built with ❤️ for SENDIT Morocco**
