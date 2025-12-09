import os
from pathlib import Path

class Growth_Marketing:
    """Growth Marketing persona loaded from markdown file"""
    
    def __init__(self):
        # Get the directory where this file is located
        current_dir = Path(__file__).parent
        md_file = current_dir / "Growth_Marketing.md"
        
        # Read the markdown content
        if md_file.exists():
            with open(md_file, 'r', encoding='utf-8') as f:
                self.content = f.read()
        else:
            self.content = ""
    
    def __str__(self):
        return self.content
    
    def __repr__(self):
        return f"Growth_Marketing(content_length={len(self.content)})"

