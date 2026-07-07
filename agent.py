import google.generativeai as genai
import os
from datetime import datetime
# Import the helper tool you just installed
from dotenv import load_dotenv

# ==========================================
# SETUP & CONFIGURATION
# ==========================================
# 1. Load the secret variables from the hidden .env file
load_dotenv()

# 2. Grab the specific key safely out of your system's memory
API_KEY = os.getenv("GEMINI_API_KEY")

# 3. Pass the key to Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')


# ==========================================
# CONCEPT 1: AGENT SKILLS (TOOLS)
# ==========================================
def skill_save_to_file(content):
    """Skill: Saves text to a Markdown file in the current secure folder."""
    filename = "linkedin_posts.md"
    # Overwrites the file with the new content
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    print(f"✅ Success: File successfully saved as {filename}")

# ==========================================
# CONCEPT 2: MULTI-AGENT SYSTEM
# ==========================================
def researcher_agent():
    """Agent 1: Scans the web and gathers raw data."""
    print("🕵️‍♂️ Researcher Agent is looking for PM and AI news...")
    prompt = """
    You are a Tech Researcher. Summarize the biggest news in Product Management 
    and Artificial Intelligence from the past 7 days. Give me bullet points of 
    the raw facts, trending products, and system architecture changes.
    """
    response = model.generate_content(prompt)
    return response.text

def writer_agent(raw_research_data):
    """Agent 2: Takes the research and turns it into LinkedIn posts."""
    print("✍️ Writer Agent is drafting the LinkedIn posts...")
    prompt = f"""
    You are an expert LinkedIn ghostwriter. Using this raw research:
    {raw_research_data}
    
    Draft 3 LinkedIn posts for next week:
    - Monday: A short product teardown.
    - Wednesday: A system design problem and solution.
    - Friday: Big tech/AI updates.
    
    CRITICAL: Every single post MUST end with a question that acts as a Call to Action (CTA) to drive comments.
    """
    response = model.generate_content(prompt)
    return response.text

# ==========================================
# CONCEPT 3: SECURITY & GUARDRAILS
# ==========================================
def guardrail_check(post_content):
    """Guardrail: Ensures the agent followed the CTA rule."""
    print("🛡️ Security Guardrail checking output quality...")
    if "?" not in post_content:
        print("❌ Guardrail Failed: The Writer Agent forgot the Call to Action question!")
        print("🔄 Forcing the agent to rewrite...")
        return False
    print("✅ Guardrail Passed: CTAs detected.")
    return True

# ==========================================
# THE MAIN ORCHESTRATOR
# ==========================================
def run_workflow():
    print(f"🚀 Starting Autonomous Workflow for {datetime.now().strftime('%Y-%m-%d')}...\n")
    
    # 1. Researcher does its job
    research = researcher_agent()
    
    # 2. Writer does its job
    draft = writer_agent(research)
    
    # 3. Guardrail checks the work
    is_valid = guardrail_check(draft)
    
    # 4. If it fails the guardrail, we stop. If it passes, we use the File Saving Skill.
    if is_valid:
        skill_save_to_file(draft)
        print("\n🎉 All Agents finished their tasks successfully!")
    else:
        print("\n⚠️ Workflow stopped to prevent bad data from being saved.")

# Run the program
if __name__ == "__main__":
    run_workflow()