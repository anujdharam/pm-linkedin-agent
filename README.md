# pm-linkedin-agent
An autonomous Product Management researcher agent and content creator which scans the public web for the latest developments, news, and tech updates around Product Management and AI from the past 7 days.


Autonomous PM LinkedIn Agent
This project is an automated AI content pipeline built with Python and Google Gemini.

How it Works: The system uses a sequential Multi-Agent architecture. The workflow begins with a Researcher Agent that analyzes the latest tech and AI trends. It passes this data to a Writer Agent, which formats the data into three structured LinkedIn posts (Product Teardown, System Design, Tech Updates).

Security: Before saving, a Guardrail function intercepts the output to verify quality (ensuring a Call to Action exists).

Execution: Finally, an Agent Skill handles writing the data to a local linkedin_posts.md file, which is then synced to GitHub.
