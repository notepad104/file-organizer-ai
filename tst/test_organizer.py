import os
import subprocess
import sys
import tempfile
from pathlib import Path

def create_dummy_files(base_dir):
    files = {
        "screenshot_2024-01-01.png": b"\x89PNG\r\n\x1a\n",
        "project_proposal.docx": b"PK\x03\x04", # Fake docx header
        "financial_report.xlsx": b"PK\x03\x04", # Fake xlsx header
        "backup_data.zip": b"PK\x03\x04", # Fake zip header
        "meeting_notes.txt": b"Meeting regarding Q1 goals and roadmap.",
        "vacation_photo.jpg": b"\xff\xd8\xff",
        "installer.dmg": b"x",
        "logo.svg": b"<svg></svg>",
        "script.py": b"print('hello world')",
        "index.html": b"<html><body><h1>Home</h1></body></html>",
        "data.csv": b"id,name,value\n1,test,100",
        "song.mp3": b"ID3",
        "video.mp4": b"\x00\x00\x00\x18ftypmp42",
        "readme.md": b"# Project Documentation\n\nThis is a readme.",
        "invoice_123.pdf": b"%PDF-1.4",
        "budget_2024.pdf": b"%PDF-1.4",
        "notes.json": b'{"key": "value"}'
    }
    
    print(f"Creating dummy files in {base_dir}...")
    for filename, content in files.items():
        path = base_dir / filename
        with open(path, "wb") as f:
            f.write(content)

def print_directory_structure(base_dir):
    print(f"\nDirectory structure of {base_dir}:")
    for root, dirs, files in os.walk(base_dir):
        level = root.replace(str(base_dir), '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f"{subindent}{f}")

def main():
    # Create a temporary directory that cleans up on exit
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        
        # 1. Setup
        create_dummy_files(temp_path)
        print_directory_structure(temp_path)
        
        # 2. Execute module
        print(f"\nRunning organizer on {temp_path}...")
        
        # Add src to PYTHONPATH so we can run the module without installing it
        env = os.environ.copy()
        src_path = Path("src").resolve()
        env["PYTHONPATH"] = str(src_path) + os.pathsep + env.get("PYTHONPATH", "")
        
        # Call the module
        subprocess.run(
            [sys.executable, "-m", "file_organizer_ai.cli", str(temp_path), "--yes"], 
            env=env,
            check=False
        )
        
        # 3. Show Result
        print("\nResulting Structure:")
        print_directory_structure(temp_path)

if __name__ == "__main__":
    main()
