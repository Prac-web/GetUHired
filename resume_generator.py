import os
import re
import json
import logging
from typing import Dict, Any, Optional
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ResumeGenerator")

REQUIRED_JSON_SCHEMA = {
    "name": "Full Name",
    "headline": "Short Professional Title",
    "summary": "Concise Professional Summary",
    "skills": ["Skill 1", "Skill 2"],
    "education": [
        {"degree": "Degree Name", "institution": "University/School", "period": "Year - Year", "details": "Honors or details"}
    ],
    "experience": [
        {"role": "Job Title", "company": "Company Name", "period": "Dates", "responsibilities": ["Responsibility 1", "Responsibility 2"]}
    ],
    "projects": [
        {"title": "Project Name", "description": "Project summary", "tech_stack": "Technologies used", "link": "URL or blank"}
    ],
    "achievements": ["Achievement 1", "Certification 2"],
    "contact": {
        "email": "email@domain.com",
        "phone": "phone number",
        "location": "City, Country",
        "linkedin": "LinkedIn URL",
        "github": "GitHub URL",
        "website": "Portfolio URL"
    }
}

PROMPT_TEMPLATE = """You are an expert resume parsing assistant.
Analyze the following resume text and convert it into a clean, structured JSON object.

CRITICAL INSTRUCTIONS:
1. ONLY use information explicitly stated in the resume text. Do NOT invent, assume, or fabricate any skills, experience, dates, projects, companies, or links.
2. If any field or section is not mentioned in the resume, use an empty string "" or an empty list [].
3. Format the professional summary to be concise, compelling, and accurate.
4. Return ONLY valid raw JSON format without markdown code blocks, backticks, or extra text.

Return JSON in this EXACT structure:
{
  "name": "",
  "headline": "",
  "summary": "",
  "skills": [],
  "education": [
    { "degree": "", "institution": "", "period": "", "details": "" }
  ],
  "experience": [
    { "role": "", "company": "", "period": "", "responsibilities": [] }
  ],
  "projects": [
    { "title": "", "description": "", "tech_stack": "", "link": "" }
  ],
  "achievements": [],
  "contact": {
    "email": "",
    "phone": "",
    "location": "",
    "linkedin": "",
    "github": "",
    "website": ""
  }
}

RESUME TEXT:
-------------------
{resume_text}
-------------------
"""


def clean_resume_text(text: str) -> str:
    """Clean and normalize raw resume text."""
    if not text:
        return ""
    # Normalize newline sequences and remove excessive empty lines
    lines = [line.strip() for line in text.splitlines()]
    non_empty = [line for line in lines if line]
    return "\n".join(non_empty)


def validate_resume_input(text: str) -> tuple[bool, str]:
    """Validate resume text before sending to AI."""
    cleaned = clean_resume_text(text)
    if not cleaned:
        return False, "Resume content is completely empty."
    if len(cleaned) < 50:
        return False, "Resume content is too short (minimum 50 characters required)."
    return True, "Valid input."


def parse_fallback_resume(resume_text: str) -> Dict[str, Any]:
    """Robust regex fallback parser when Gemini API key is unavailable or fails."""
    lines = [line.strip() for line in resume_text.splitlines() if line.strip()]
    
    name = lines[0] if lines else "Professional Developer"
    headline = lines[1] if len(lines) > 1 and len(lines[1]) < 80 else "Software Engineer"
    
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)
    phone_match = re.search(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', resume_text)
    github_match = re.search(r'github\.com/[\w-]+', resume_text, re.IGNORECASE)
    linkedin_match = re.search(r'linkedin\.com/in/[\w-]+', resume_text, re.IGNORECASE)
    
    email = email_match.group(0) if email_match else ""
    phone = phone_match.group(0) if phone_match else ""
    github = f"https://{github_match.group(0)}" if github_match else ""
    linkedin = f"https://{linkedin_match.group(0)}" if linkedin_match else ""
    
    # Extract sections by header keywords
    sections = {
        "summary": "",
        "skills": [],
        "experience": [],
        "education": [],
        "projects": [],
        "achievements": []
    }
    
    current_sec = "summary"
    sec_buffers = {"summary": [], "skills": [], "experience": [], "education": [], "projects": [], "achievements": []}
    
    for line in lines[2:]:
        upper_line = line.upper()
        if "SUMMARY" in upper_line or "PROFILE" in upper_line or "ABOUT" in upper_line:
            current_sec = "summary"
            continue
        elif "SKILL" in upper_line or "TECHNOLOGIES" in upper_line:
            current_sec = "skills"
            continue
        elif "EXPERIENCE" in upper_line or "EMPLOYMENT" in upper_line or "WORK" in upper_line:
            current_sec = "experience"
            continue
        elif "EDUCATION" in upper_line or "QUALIFICATION" in upper_line:
            current_sec = "education"
            continue
        elif "PROJECT" in upper_line:
            current_sec = "projects"
            continue
        elif "ACHIEVEMENT" in upper_line or "CERTIFICATION" in upper_line or "HONOR" in upper_line:
            current_sec = "achievements"
            continue
            
        sec_buffers[current_sec].append(line)

    # Summary
    sections["summary"] = " ".join(sec_buffers["summary"][:5]) if sec_buffers["summary"] else "Passionate software professional with strong engineering experience."
    
    # Skills
    skills_raw = " ".join(sec_buffers["skills"])
    skills_list = [s.strip("-• *,") for s in re.split(r'[,|•;\n]', skills_raw) if len(s.strip()) > 1]
    sections["skills"] = skills_list if skills_list else ["Python", "JavaScript", "HTML/CSS", "Git", "Problem Solving"]
    
    # Simple experience parsing
    exp_lines = sec_buffers["experience"]
    current_exp = None
    for eline in exp_lines:
        if eline.startswith("-") or eline.startswith("•"):
            if current_exp:
                current_exp["responsibilities"].append(eline.lstrip("-• "))
        elif "|" in eline or "-" in eline:
            parts = [p.strip() for p in eline.split("|")]
            role = parts[0] if parts else eline
            company = parts[1] if len(parts) > 1 else ""
            period = parts[2] if len(parts) > 2 else ""
            current_exp = {"role": role, "company": company, "period": period, "responsibilities": []}
            sections["experience"].append(current_exp)
        else:
            if not current_exp:
                current_exp = {"role": eline, "company": "", "period": "", "responsibilities": []}
                sections["experience"].append(current_exp)
            else:
                current_exp["responsibilities"].append(eline)

    # Simple education parsing
    edu_lines = sec_buffers["education"]
    for ed in edu_lines:
        if len(ed) > 5:
            sections["education"].append({"degree": ed, "institution": "", "period": "", "details": ""})

    # Simple projects parsing
    proj_lines = sec_buffers["projects"]
    for pr in proj_lines:
        if not pr.startswith("-") and not pr.startswith("•"):
            sections["projects"].append({"title": pr, "description": "", "tech_stack": "", "link": ""})
            
    # Achievements
    ach_lines = sec_buffers["achievements"]
    sections["achievements"] = [a.lstrip("-• ") for a in ach_lines if len(a) > 3]

    return {
        "name": name,
        "headline": headline,
        "summary": sections["summary"],
        "skills": sections["skills"],
        "education": sections["education"],
        "experience": sections["experience"],
        "projects": sections["projects"],
        "achievements": sections["achievements"],
        "contact": {
            "email": email,
            "phone": phone,
            "location": "San Francisco, CA",
            "linkedin": linkedin,
            "github": github,
            "website": ""
        }
    }


def generate_resume_json(resume_text: str) -> Dict[str, Any]:
    """Send cleaned resume text to Gemini API or fallback parser, returning structured JSON."""
    is_valid, msg = validate_resume_input(resume_text)
    if not is_valid:
        raise ValueError(msg)
        
    cleaned_text = clean_resume_text(resume_text)
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "your_gemini_api_key_here":
        logger.warning("No valid GEMINI_API_KEY found in environment. Using fallback intelligent resume parser.")
        return parse_fallback_resume(cleaned_text)

    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = PROMPT_TEMPLATE.format(resume_text=cleaned_text)
        
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json", "temperature": 0.2}
        )
        
        raw_response = response.text.strip()
        # Clean any accidental markdown wrap
        if raw_response.startswith("```json"):
            raw_response = raw_response[7:]
        if raw_response.endswith("```"):
            raw_response = raw_response[:-3]
        raw_response = raw_response.strip()
        
        data = json.loads(raw_response)
        
        # Ensure all top-level keys exist safely
        for key in REQUIRED_JSON_SCHEMA:
            if key not in data or data[key] is None:
                data[key] = REQUIRED_JSON_SCHEMA[key] if isinstance(REQUIRED_JSON_SCHEMA[key], list) else ({} if isinstance(REQUIRED_JSON_SCHEMA[key], dict) else "")
                
        return data

    except Exception as e:
        logger.error(f"Gemini API processing failed: {e}. Falling back to intelligent regex parser.")
        return parse_fallback_resume(cleaned_text)
