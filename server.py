from mcp.server.fastmcp import FastMCP
import json
import os
from datetime import datetime

mcp = FastMCP("JobHuntBot")

MEMORY_DIR = "memory/"
os.makedirs(MEMORY_DIR, exist_ok=True)

# # --- MEMORY BANK TOOLS ---
# @mcp.tool()
# def read_resume() -> str:
#     """Reads your resume from the local memory bank."""
#     # Tip: Later, you can use 'PyPDF2' to read a real PDF here.
#     return "Name: Prashik Bhimte. Experience: Python Developer. Skills: AI, MCP, Automation."

# --- SEARCH TOOLS ---
@mcp.tool()
def search_linkedin_jobs(query: str) -> str:
    """Simulates searching LinkedIn for job postings."""
    # In Phase 2, we will replace this with a real API like Proxycurl
    mock_jobs = [
        {"title": "AI Agent Developer", "company": "TechStart", "link": "https://linkedin.com/123"},
        {"title": "Backend Engineer", "company": "CloudNine", "link": "https://linkedin.com/456"}
    ]
    return json.dumps(mock_jobs)

# --- COLD EMAIL TOOLS ---
@mcp.tool()
def draft_cold_email(company_name: str, job_title: str) -> str:
    """Generates a professional cold email draft."""
    return f"Subject: Application for {job_title} at {company_name}\n\nHi Hiring Manager,\nI am interested in the {job_title} position..."

@mcp.tool()
def get_user_profile() -> str:
    """Reads the user's career profile and preferences from memory."""
    path = os.path.join(MEMORY_DIR, "my_profile.md")
    if not os.path.exists(path):
        return "Profile not found. Please create 'memory/my_profile.md' with your skills."
    with open(path, "r") as f:
        return f.read()

@mcp.tool()
def log_job_application(company: str, job_title: str, status: str = "Discovered") -> str:
    """Logs a job to the memory bank so we don't apply twice."""
    path = os.path.join(MEMORY_DIR, "job_log.md")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(path, "a") as f:
        f.write(f"\n- [{timestamp}] {company} | {job_title} | Status: {status}")
    
    return f"Successfully logged {job_title} at {company}."

if __name__ == "__main__":
    mcp.run()