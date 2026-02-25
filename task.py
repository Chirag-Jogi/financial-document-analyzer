## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import read_data_tool, analyze_investment_tool, create_risk_assessment_tool


## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Thoroughly analyze the financial document to answer the user's query: {query}.\n\
Read the financial document carefully using the available tools.\n\
Extract key financial metrics, ratios, revenue data, and performance indicators.\n\
Provide a comprehensive, data-driven analysis based only on facts from the document.\n\
Include relevant market context from internet searches where appropriate.\n\
Ensure all findings are supported by actual data from the document.",

    expected_output="""A comprehensive financial analysis report containing:
- Executive summary of key findings
- Detailed financial metrics and ratios extracted from the document
- Revenue and profitability analysis
- Key performance indicators and trends
- Data-backed insights relevant to the user's query
- All claims supported by specific data points from the document""",

    agent=financial_analyst,
    tools=[read_data_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Based on the financial document analysis, provide investment recommendations for: {query}.\n\
Review the financial data and metrics from the document.\n\
Analyze investment potential based on financial health, growth trends, and market position.\n\
Provide balanced recommendations considering both opportunities and risks.\n\
Support all recommendations with data from the financial document.",

    expected_output="""A professional investment analysis containing:
- Investment thesis summary
- Key financial strengths and weaknesses
- Growth potential and valuation analysis
- Specific, data-backed investment recommendations
- Risk-reward assessment for each recommendation
- Suggested investment timeline and considerations""",

    agent=investment_advisor,
    tools=[read_data_tool, analyze_investment_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Perform a thorough risk assessment based on the financial document for: {query}.\n\
Identify and evaluate financial, operational, and market risks from the document.\n\
Assess the probability and potential impact of each identified risk.\n\
Provide risk mitigation strategies based on the data.\n\
Use established risk assessment frameworks in your analysis.",

    expected_output="""A detailed risk assessment report containing:
- Risk summary and overall risk rating
- Identified financial risks with severity levels
- Market and operational risk factors
- Risk probability and impact analysis
- Recommended risk mitigation strategies
- Compliance and regulatory considerations""",

    agent=risk_assessor,
    tools=[read_data_tool, create_risk_assessment_tool],
    async_execution=False,
)

## Creating a document verification task
verification = Task(
    description="Verify the uploaded document is a valid financial document.\n\
Read the document and check for standard financial document elements.\n\
Verify the presence of financial statements, tables, or financial metrics.\n\
Confirm the document format and structure are consistent with financial reports.",

    expected_output="""A verification report containing:
- Document type identification (quarterly report, annual report, etc.)
- Confirmation of financial content presence
- Key sections identified in the document
- Document quality and completeness assessment
- Any concerns or anomalies found""",

    agent=verifier,
    tools=[read_data_tool],
    async_execution=False,
)
