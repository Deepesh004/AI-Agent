# AI Research Agent

An intelligent AI agent that performs comprehensive research on user queries by combining web search, content extraction, and LLM-powered summarization. The agent creates structured reports and stores them in a database for easy retrieval through a web interface.

## Features

- 🔍 **Web Search Integration**: Uses Tavily API to find relevant sources
- 📄 **Content Extraction**: Extracts clean text from HTML pages and PDFs using trafilatura and PyPDF2
- 🤖 **AI Summarization**: Uses OpenAI GPT to generate comprehensive summaries
- 💾 **Database Storage**: Stores research reports in SQLite for persistence
- 🌐 **Web Interface**: Clean, responsive web UI for submitting queries and viewing reports
- 🔒 **Error Handling**: Graceful handling of blocked sites and API failures
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Architecture

```
AI Research Agent
├── Web Search (Tavily API) - Finds 2-3 useful sources
├── Content Extraction (trafilatura/PyPDF2) - Extracts clean text
├── LLM Summarization (OpenAI) - Creates structured reports
├── Database (SQLite) - Stores reports for later retrieval
└── Web Interface (Flask) - User-friendly interface
```

## Installation

### Prerequisites

- Python 3.8 or higher
- API keys for Tavily and OpenAI

### Setup Steps

1. **Clone and navigate to the project directory:**
   ```bash
   cd ai-agent-intern
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys:**
   Edit the `.env` file and add your API keys:
   ```
   TAVILY_API_KEY=your_tavily_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the application:**
   ```bash
   python run.py
   ```

5. **Open your browser:**
   Navigate to `http://localhost:5000`

## Usage

### Making Research Queries

1. Go to the home page
2. Enter your research query (e.g., "Latest research on AI in education")
3. Click "Start Research"
4. Wait for the agent to process your query
5. View the structured report with summary, key points, and sources

### Viewing Past Reports

- Click "Reports" in the navigation bar
- Browse all your previous research reports
- Click on any report to view the full details
- Use the search functionality to find specific reports

## API Keys Setup

### Tavily API Key
1. Sign up at [Tavily](https://tavily.com)
2. Get your API key from the dashboard
3. Add to `.env`: `TAVILY_API_KEY=your_key_here`

### OpenAI API Key
1. Sign up at [OpenAI](https://platform.openai.com)
2. Go to API keys section
3. Create a new API key
4. Add to `.env`: `OPENAI_API_KEY=your_key_here`

## Example Results

### Sample Query: "Impact of Mediterranean diet on heart health"

**Summary:**
The Mediterranean diet has been extensively studied and shows significant benefits for heart health. Research consistently demonstrates that this dietary pattern reduces the risk of cardiovascular disease through multiple mechanisms including improved lipid profiles, reduced inflammation, and better blood pressure control.

**Key Points:**
- Reduces risk of heart disease by 30-50%
- Improves cholesterol levels and blood pressure
- Contains anti-inflammatory compounds
- Associated with lower risk of stroke
- May help with weight management

**Sources:**
- American Heart Association research papers
- Harvard Medical School studies
- European Journal of Cardiology publications

## Project Structure

```
ai-agent-intern/
├── src/                    # Core agent modules
│   ├── database.py        # SQLite database operations
│   ├── web_search.py      # Tavily API integration
│   ├── content_extractor.py # HTML/PDF content extraction
│   ├── llm_client.py      # OpenAI API integration
│   └── research_agent.py  # Main agent orchestration
├── web/                   # Flask web application
│   └── app.py            # Main web application
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── reports.html      # Reports listing
│   ├── report.html       # Individual report view
│   └── error.html        # Error page
├── data/                  # Database storage
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── run.py               # Application entry point
└── README.md            # This file
```

## Error Handling

The agent handles various error scenarios gracefully:

- **API Failures**: Shows friendly error messages when search or LLM APIs fail
- **Blocked Sites**: Detects and skips websites that block scraping
- **Content Extraction**: Handles malformed HTML or corrupted PDFs
- **Database Errors**: Continues operation even if database operations fail
- **Network Issues**: Retries failed requests with appropriate timeouts

## Development

### Adding New Features

1. **New Search Providers**: Add new search APIs in `src/web_search.py`
2. **Content Extractors**: Extend `src/content_extractor.py` for new content types
3. **LLM Providers**: Add support for other LLM APIs in `src/llm_client.py`
4. **Export Formats**: Add PDF/JSON export functionality

### Testing

Run the application in development mode:
```bash
export FLASK_ENV=development
python run.py
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational purposes. Please respect the terms of service of all APIs used.

## Acknowledgments

- [Tavily](https://tavily.com) for excellent search API
- [OpenAI](https://openai.com) for GPT models
- [Flask](https://flask.palletsprojects.com) for the web framework
- [Bootstrap](https://getbootstrap.com) for the UI components

## Support

For issues or questions:
1. Check the error messages in the web interface
2. Review the application logs
3. Ensure API keys are correctly configured
4. Verify internet connectivity for external API calls

---

**Built with ❤️ for the AI Agent Intern Take-Home Assignment**
