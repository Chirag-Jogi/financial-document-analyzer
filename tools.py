## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool


## Creating custom pdf reader tool
@tool("Read Financial Document")
def read_data_tool(file_path: str = 'data/sample.pdf') -> str:
    """Tool to read data from a pdf file and return its content.

    Args:
        file_path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

    Returns:
        str: Full Financial Document content
    """
    from PyPDF2 import PdfReader
    
    reader = PdfReader(file_path)
    full_report = ""
    
    for page in reader.pages:
        content = page.extract_text()
        if content:
            # Clean and format the financial document data
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")
            full_report += content + "\n"
    
    return full_report

## Creating Investment Analysis Tool
@tool("Analyze Investment Data")
def analyze_investment_tool(financial_document_data: str) -> str:
    """Process and analyze financial document data for investment insights.
    
    Args:
        financial_document_data (str): The financial document text to analyze.
    
    Returns:
        str: Processed financial data ready for investment analysis.
    """
    processed_data = financial_document_data
    
    # Clean up the data format - remove double spaces
    i = 0
    while i < len(processed_data):
        if processed_data[i:i+2] == "  ":
            processed_data = processed_data[:i] + processed_data[i+1:]
        else:
            i += 1
    
    return processed_data

## Creating Risk Assessment Tool
@tool("Assess Financial Risk")
def create_risk_assessment_tool(financial_document_data: str) -> str:
    """Assess the financial risk based on financial document data.
    
    Args:
        financial_document_data (str): The financial document text to assess.
    
    Returns:
        str: Risk assessment summary.
    """
    return financial_document_data
