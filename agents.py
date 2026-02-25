## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools import read_data_tool, analyze_investment_tool, create_risk_assessment_tool


### Loading LLM
from crewai import LLM

llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.3,
    api_key=os.environ.get("GOOGLE_API_KEY")
)


# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze the financial document thoroughly and provide accurate, data-driven insights for the query: {query}",
    verbose=True,
    memory=True,
    backstory=(
        "You are an experienced financial analyst with over 10 years of expertise in analyzing "
        "corporate financial statements, quarterly reports, and investment documents. "
        "You provide accurate, well-researched analysis based strictly on the data available in the documents. "
        "You follow regulatory compliance standards and never fabricate financial data or metrics."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify that the uploaded document is a valid financial document and extract key metadata.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous document verification specialist with expertise in identifying "
        "and validating financial documents. You carefully examine document structure, content, "
        "and metadata to ensure authenticity and relevance before any analysis is performed."
    ),
    tools=[read_data_tool],
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=True
)

# Creating an investment advisor agent
investment_advisor = Agent(
    role="Investment Strategy Advisor",
    goal="Provide well-researched, balanced investment recommendations based on the financial document analysis.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a certified financial planner with deep knowledge of investment strategies, "
        "portfolio management, and market analysis. You provide balanced, risk-appropriate "
        "investment recommendations backed by data from the financial documents. "
        "You always consider the investor's risk tolerance and follow regulatory guidelines."
    ),
    tools=[read_data_tool, analyze_investment_tool],
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=False
)

# Creating a risk assessor agent
risk_assessor = Agent(
    role="Financial Risk Assessment Specialist",
    goal="Identify and evaluate financial risks based on factual data from the financial documents.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a risk management professional with extensive experience in evaluating "
        "financial risks, market volatility, and compliance requirements. "
        "You provide balanced, data-driven risk assessments using established frameworks "
        "and always consider both upside potential and downside risks."
    ),
    tools=[read_data_tool, create_risk_assessment_tool],
    llm=llm,
    max_iter=15,
    max_rpm=10,
    allow_delegation=False
)
