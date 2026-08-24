import os
import sys
import json
import logging
from resume_generator import generate_resume_json, validate_resume_input
from template_engine import render_portfolio_html

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("CLI_Main")

INPUT_FILE = "resume.txt"
OUTPUT_FILE = "portfolio.html"

def main():
    logger.info("=== GetUHired: AI-Assisted Resume/Portfolio Generator ===")
    
    # 1. Check if input file exists
    if not os.path.exists(INPUT_FILE):
        logger.error(f"Error: Input file '{INPUT_FILE}' was not found in the root directory.")
        logger.info("Please create a 'resume.txt' file with your resume text and try again.")
        sys.exit(1)
        
    # 2. Read resume content
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            raw_resume_text = f.read()
    except Exception as e:
        logger.error(f"Error reading file '{INPUT_FILE}': {e}")
        sys.exit(1)
        
    # 3. Validate input content
    is_valid, msg = validate_resume_input(raw_resume_text)
    if not is_valid:
        logger.error(f"Input Validation Failed: {msg}")
        sys.exit(1)
        
    logger.info(f"Loaded '{INPUT_FILE}' successfully ({len(raw_resume_text)} characters).")
    logger.info("Sending resume data to Gemini API parser...")
    
    # 4. Generate structured JSON
    try:
        parsed_data = generate_resume_json(raw_resume_text)
        logger.info(f"Successfully extracted structured data for: {parsed_data.get('name', 'Unknown')}")
    except Exception as e:
        logger.error(f"Failed to parse resume JSON: {e}")
        sys.exit(1)
        
    # 5. Render HTML portfolio
    try:
        html_output = render_portfolio_html(parsed_data, template_type="modern")
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write(html_output)
        logger.info(f"Success! Output portfolio generated at: {OUTPUT_FILE}")
        logger.info("You can open 'portfolio.html' in any web browser to view your portfolio.")
    except Exception as e:
        logger.error(f"Failed to generate HTML portfolio: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
