import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def analyze_sector(sector: str, market_data: list):
    prompt = f"""
    Analyze Indian {sector} sector using this market data:

    {market_data}

    Return structured markdown report:

    # {sector.capitalize()} Sector Analysis

    ## Current Trends
    ## Trade Opportunities
    ## Risks
    ## Recommendation
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception:
        report = f"# {sector.capitalize()} Sector Analysis\n\n"
        report += "## Current Trends\n"

        for item in market_data:
            report += f"- {item}\n"

        report += "\n## Trade Opportunities\n"
        report += "- Export opportunities growing\n"
        report += "- Domestic investment potential\n"

        report += "\n## Risks\n"
        report += "- Policy uncertainty\n"
        report += "- International competition\n"

        report += "\n## Recommendation\n"
        report += "- Monitor policy updates and sector demand"

        return report