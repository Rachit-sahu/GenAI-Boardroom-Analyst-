📊 **GenAI Boardroom Analyst**

AI-Powered Financial Document Analysis for Executive Decision Making

GenAI Boardroom Analyst transforms complex financial documents into actionable executive briefings. Using the power of artificial intelligence, this tool processes earnings call transcripts, analyst reports, and corporate filings to generate comprehensive strategic insights, risk assessments, and opportunity identification — tailored for C-suite executives.
<img width="1028" height="816" alt="gen ai ss" src="https://github.com/user-attachments/assets/57b55554-4a54-4f34-beb4-296113248b09" />


🚀 **Features**

📄 Document Processing

Multi-format Support: Upload PDF and TXT files

Intelligent Text Extraction: Advanced PDF parsing with fallbacks

Batch Processing: Analyze multiple documents simultaneously

🤖 **AI-Powered Analysis**

Executive Briefings: Summaries designed for executives

Risk Assessment: Automated identification of business risks

Opportunity Analysis: Priority-ranked opportunities

Competitor Intelligence: Market positioning & competitive threats

Strategic Recommendations: Actionable steps with timeframes

📊 **Interactive Visualizations**

Risk Distribution: Charts by severity

Opportunity Prioritization: Interactive dashboards

Competitor Comparison: Tabular + visual analysis

Export: Reports available in TXT and CSV formats

🛠️ **Technology Stack**

Frontend: Streamlit

AI Engine: OpenAI GPT-4o

Document Processing: pdfplumber, PyPDF2

Visualization: Plotly Express & Graph Objects

Data Analysis: pandas

Language: Python 3.11+

📋 **Prerequisites**

Python 3.11+

OpenAI API Key (Get one here
)

🔧 **Installation**
# Clone the repository
git clone (https://github.com/Rachit-sahu/GenAI-Boardroom-Analyst-/tree/main)

cd genai-boardroom-analyst

# Install dependencies
pip install -r requirements.txt

# (Optional) Install via pyproject.toml
pip install -e .

Environment Variables

Set your OpenAI key either via terminal:

export OPENAI_API_KEY="your-openai-api-key-here"


Or in .streamlit/secrets.toml:

OPENAI_API_KEY = "your-openai-api-key-here"

Run the App
streamlit run app.py

🎯 **Usage**

Upload Documents

Earnings call transcripts

Analyst research reports

Financial statements & SEC filings

Investor presentations

Generate Analysis

Click Generate Executive Briefing

AI extracts insights & produces structured outputs

Review Results

Executive summary

Risks with severity levels

Strategic opportunities (priority-ranked)

Competitor landscape

Recommendations with timeframes

Export Insights

Download reports as TXT

Export data as CSV for further analysis

📂 **Project Structure**
genai-boardroom-analyst/
├── app.py                  # Streamlit app entry point
├── ai_analyst.py           # AI integration with GPT-4o
├── document_processor.py   # PDF & TXT parsing
├── utils.py                # Charts, formatting, exports
├── .streamlit/
│   └── config.toml         # Streamlit config
├── requirements.txt        # Dependencies
├── pyproject.toml          # Project config
└── README.md               # Documentation

🔍 **Key Modules**

ai_analyst.py → GPT-powered analysis & structured output

document_processor.py → Multi-format document parsing

utils.py → Visualizations, metrics, export utilities

🤝 Contributing

Fork the repo

Create a branch (git checkout -b feature/amazing-feature)

Commit (git commit -m 'Add amazing feature')

Push (git push origin feature/amazing-feature)

Open a PR

📄 License

This project is licensed under the MIT License – see LICENSE

**Acknowledgments**

OpenAI for GPT-4o

Streamlit for an intuitive UI framework

Python Community for amazing libraries
