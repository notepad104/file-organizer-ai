import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# AWS Configuration
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
AWS_PROFILE = os.getenv("AWS_PROFILE", "default")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "anthropic.claude-3-haiku-20240307-v1:0")

# File Processing Configuration
MAX_FILE_SIZE_MB = 10
BINARY_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.ico',  # Images
    '.mp3', '.wav', '.aac', '.flac', '.m4a',  # Audio
    '.mp4', '.mov', '.avi', '.mkv', '.wmv',  # Video
    '.zip', '.tar', '.gz', '.7z', '.rar',  # Archives
    '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',  # Documents (often binary-like)
    '.exe', '.dll', '.so', '.dylib', '.bin',  # Executables
    '.pyc', '.class', '.o', '.obj'  # Compiled code
}

# AI Prompts
PLANNING_PROMPT = """
You are an expert file organizer. I will give you a list of filenames.
Your goal is to group them into logical folders based on their names and extensions.
Return ONLY a JSON object mapping filenames to their new folder paths.
Do not explain. Do not add markdown formatting.

Example input:
["resume.pdf", "budget.xlsx", "logo.png", "script.py"]

Example output:
{{
    "resume.pdf": "Documents/Personal",
    "budget.xlsx": "Documents/Financial",
    "logo.png": "Images/Assets",
    "script.py": "Code/Scripts"
}}

Files to organize:
{files}
"""

VERIFICATION_PROMPT = """
You are verifying a file organization decision.
Filename: {filename}
Proposed Folder: {proposed_folder}
File Content Snippet (first 1000 chars):
{content_snippet}

Does this content belong in this folder?
If yes, return the proposed folder.
If no, suggest a better folder based on the content.
Return ONLY the folder path as a string. No JSON, no quotes, no explanation.
"""
