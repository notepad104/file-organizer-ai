import os
import shutil
from pathlib import Path
from typing import List, Set
import mimetypes

from .config import BINARY_EXTENSIONS, MAX_FILE_SIZE_MB

def is_binary_file(file_path: Path) -> bool:
    """
    Check if a file is binary based on extension or content.
    """
    # Check extension first (fast)
    if file_path.suffix.lower() in BINARY_EXTENSIONS:
        return True
        
    # Check mime type
    mime_type, _ = mimetypes.guess_type(file_path)
    if mime_type and not mime_type.startswith('text/'):
        return True
        
    # Check content (slower but more accurate for unknown extensions)
    try:
        with open(file_path, 'tr') as check_file:
            check_file.read(1024)
            return False
    except:
        return True

def get_file_content_snippet(file_path: Path, max_chars: int = 1000) -> str:
    """
    Safely read the first N characters of a text file.
    Returns a placeholder string for binary files or read errors.
    """
    if is_binary_file(file_path):
        return "[Binary File - Content Skipped]"
        
    try:
        file_size_mb = file_path.stat().st_size / (1024 * 1024)
        if file_size_mb > MAX_FILE_SIZE_MB:
            return "[File Too Large - Content Skipped]"
            
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read(max_chars)
    except Exception as e:
        return f"[Error reading file: {str(e)}]"

def get_files_in_directory(directory: Path) -> List[str]:
    """
    Get a list of filenames in the directory, excluding hidden files.
    """
    return [
        f.name for f in directory.iterdir() 
        if f.is_file() and not f.name.startswith('.')
    ]

def safe_move_file(src: Path, dest_folder: Path, dry_run: bool = False) -> bool:
    """
    Move a file to a destination folder, creating the folder if needed.
    Handles name collisions by appending a counter.
    """
    if not dry_run:
        dest_folder.mkdir(parents=True, exist_ok=True)
        
    dest_path = dest_folder / src.name
    
    # Handle duplicates
    counter = 1
    while dest_path.exists() and dest_path != src:
        stem = src.stem
        suffix = src.suffix
        dest_path = dest_folder / f"{stem}_{counter}{suffix}"
        counter += 1
        
    if dry_run:
        return True
        
    try:
        shutil.move(str(src), str(dest_path))
        return True
    except Exception as e:
        print(f"Error moving {src.name}: {e}")
        return False
