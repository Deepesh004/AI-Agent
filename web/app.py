from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
import logging
from datetime import datetime
from src.research_agent import ResearchAgent
from src.database import Database

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Load configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
DATABASE_PATH = os.environ.get('DATABASE_PATH', 'data/reports.db')

# Set template and static folder paths
app.template_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'templates')
app.static_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static')

# Initialize components
db = Database(DATABASE_PATH)

# Initialize agent (will be done when API keys are available)
agent = None

def init_agent():
    """Initialize the research agent with API keys."""
    global agent
    if agent is None:
        tavily_key = os.environ.get('TAVILY_API_KEY')
        openai_key = os.environ.get('OPENAI_API_KEY')

        if tavily_key and openai_key:
            agent = ResearchAgent(tavily_key, openai_key, DATABASE_PATH)
        else:
            logger.warning("API keys not configured. Research functionality will be disabled.")

@app.route('/')
def index():
    """Home page with search form."""
    return render_template('index.html')

@app.route('/research', methods=['POST'])
def research():
    """Handle research requests."""
    if agent is None:
        init_agent()

    if agent is None:
        return jsonify({
            'success': False,
            'error': 'API keys not configured. Please set TAVILY_API_KEY and OPENAI_API_KEY environment variables.'
        }), 400

    query = request.form.get('query', '').strip()
    if not query:
        return jsonify({'success': False, 'error': 'Query is required'}), 400

    try:
        result = agent.research_query(query)

        if result['success']:
            return jsonify(result)
        else:
            return jsonify(result), 400

    except Exception as e:
        logger.error(f"Research request failed: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/reports')
def reports():
    """List all reports."""
    try:
        reports_data = db.get_all_reports()
        reports = []

        for row in reports_data:
            report_id, query, sources, summary, key_points, created_at = row
            reports.append({
                'id': report_id,
                'query': query,
                'summary': summary,
                'created_at': created_at,
                'sources_count': len(sources.split('},{')) if sources else 0
            })

        return render_template('reports.html', reports=reports)

    except Exception as e:
        logger.error(f"Failed to load reports: {str(e)}")
        return render_template('reports.html', reports=[], error=str(e))

@app.route('/report/<int:report_id>')
def view_report(report_id):
    """View a specific report."""
    try:
        row = db.get_report(report_id)

        if row is None:
            return render_template('error.html', message="Report not found"), 404

        report_id, query, sources, summary, key_points, created_at = row

        # Parse JSON data
        import json
        sources_list = json.loads(sources) if sources else []
        key_points_list = json.loads(key_points) if key_points else []

        report = {
            'id': report_id,
            'query': query,
            'summary': summary,
            'key_points': key_points_list,
            'sources': sources_list,
            'created_at': created_at
        }

        return render_template('report.html', report=report)

    except Exception as e:
        logger.error(f"Failed to load report {report_id}: {str(e)}")
        return render_template('error.html', message="Failed to load report"), 500

@app.route('/search', methods=['GET'])
def search_reports():
    """Search reports by query."""
    search_term = request.args.get('q', '').strip()

    if not search_term:
        return redirect(url_for('reports'))

    try:
        reports_data = db.search_reports(search_term)
        reports = []

        for row in reports_data:
            report_id, query, sources, summary, key_points, created_at = row
            reports.append({
                'id': report_id,
                'query': query,
                'summary': summary,
                'created_at': created_at,
                'sources_count': len(sources.split('},{')) if sources else 0
            })

        return render_template('reports.html', reports=reports, search_term=search_term)

    except Exception as e:
        logger.error(f"Search failed: {str(e)}")
        return render_template('reports.html', reports=[], error=str(e))

if __name__ == '__main__':
    init_agent()
    app.run(debug=True, host='0.0.0.0', port=5000)
