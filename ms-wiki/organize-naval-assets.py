#!/usr/bin/env python3
"""
Naval Asset Image Organizer & Markdown Link Validator
=====================================================
This script automates the organization, renaming, and deployment of local image assets
to align perfectly with the Obsidian-style wiki-link visual galleries defined in 
your submarine reference markdown files (e.g., SUB_US_Tench.md, SUB_US_Salmon.md).

How it works:
1. Creates a clean, structured staging environment for your raw images.
2. Renames files using systematic, standardized naming conventions.
3. Automatically copies/moves organized images to your target local vault attachments directory.
4. Performs a dry-run validation so you can inspect changes before any file is altered.

No external dependencies required! Runs entirely on Python's standard library.
"""

import os
import shutil
import sys
from pathlib import Path

# --- CONFIGURATION DEFAULTS ---
DEFAULT_ATTACHMENTS_DIR = "attachments"  # Default folder name for local wiki-links
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tiff", ".bmp"}

CATEGORIES = {
    "technical": {
        "folder": "technical_drawings",
        "pattern": "{class_name}_Top",  # First file will be _Top, second _Outboard, etc.
        "fixed_names": ["Top", "Outboard"],
        "description": "Schematics, blueprints, and line-drawings"
    },
    "historical": {
        "folder": "historical_photos",
        "pattern": "{class_name}_{index:02d}",  # e.g., Tench_01, Tench_02
        "description": "Archival wartime and shipyard photographs"
    },
    "renders": {
        "folder": "3d_renders",
        "pattern": "{class_name}_Render_{index:02d}",  # e.g., Tench_Render_01, Tench_Render_02
        "description": "3D asset renders, wireframes, and detail close-ups"
    },
    "comparative": {
        "folder": "comparative_references",
        "pattern": "{class_name}_Comparison",
        "fixed_names": ["Comparison"],
        "description": "Line drawings or charts comparing related classes"
    }
}

def print_banner():
    banner = """
======================================================================
  ⚓ NAVAL ASSET IMAGE ORGANIZER & WIKI-LINK ALIGNER ⚓
======================================================================
This tool organizes raw images into the systematic naming schema
required by your submarine reference markdown templates.
    """
    print(banner)

def setup_directories(base_path: Path):
    """Creates the input staging folders and the output attachments folder."""
    print("\n[+] Setting up directory structures...")
    
    # Create input directories for staging
    input_base = base_path / "raw_staging"
    input_base.mkdir(exist_ok=True)
    print(f"  Staging root directory: {input_base}/")
    
    for cat, info in CATEGORIES.items():
        cat_path = input_base / info["folder"]
        cat_path.mkdir(exist_ok=True)
        print(f"    - Created category folder: {cat_path.name}/ ({info['description']})")
        
    # Create output directory
    output_dir = base_path / DEFAULT_ATTACHMENTS_DIR
    output_dir.mkdir(exist_ok=True)
    print(f"  Target attachments directory: {output_dir}/")
    print("\n[!] Setup complete. Drop your raw images into the respective 'raw_staging/' folders, then re-run this script to organize them.")

def process_images(base_path: Path, class_name: str, dry_run: bool = True):
    """Scans raw_staging, plans renaming, and executes moves/copies."""
    input_base = base_path / "raw_staging"
    output_dir = base_path / DEFAULT_ATTACHMENTS_DIR
    
    if not input_base.exists():
        print(f"\n[-] Error: Staging directory '{input_base}' not found.")
        print("    Please run the script with '--setup' first to generate the folders.")
        return

    class_clean = class_name.strip().replace(" ", "_")
    print(f"\n[*] Scanning staging folders for class: '{class_clean}'")
    if dry_run:
        print("[DRY-RUN MODE] No files will actually be modified or moved.")
        
    execution_plan = []
    
    for cat_key, cat_info in CATEGORIES.items():
        cat_dir = input_base / cat_info["folder"]
        if not cat_dir.exists():
            continue
            
        # Get all image files sorted alphabetically
        raw_files = sorted(
            [f for f in cat_dir.iterdir() if f.is_file() and f.suffix.lower() in ALLOWED_EXTENSIONS]
        )
        
        if not raw_files:
            print(f"  - {cat_info['folder']}: No files found.")
            continue
            
        print(f"  - {cat_info['folder']}: Found {len(raw_files)} files.")
        
        for idx, file_path in enumerate(raw_files, start=1):
            ext = file_path.suffix.lower()
            
            # Determine target filename
            if "fixed_names" in cat_info:
                fixed_list = cat_info["fixed_names"]
                if idx - 1 < len(fixed_list):
                    suffix_name = fixed_list[idx - 1]
                else:
                    suffix_name = f"{fixed_list[-1]}_{idx - len(fixed_list)}"
                new_name = f"{class_clean}_{suffix_name}{ext}"
            else:
                new_name = cat_info["pattern"].format(class_name=class_clean, index=idx) + ext
                
            dest_path = output_dir / new_name
            execution_plan.append((file_path, dest_path))

    if not execution_plan:
        print("\n[-] No images found in staging to process. Please place raw images into 'raw_staging/' subfolders.")
        return

    # Print the plan
    print("\nPlanned Operations:")
    print("-" * 80)
    for src, dest in execution_plan:
        print(f"  {src.relative_to(base_path)}   ===>   {dest.relative_to(base_path)}")
    print("-" * 80)

    if dry_run:
        print(f"\n[+] Dry-run complete. {len(execution_plan)} file operations planned.")
        print("    If this looks correct, run the script with the '--execute' flag to apply changes.")
    else:
        print(f"\n[+] Executing {len(execution_plan)} file operations...")
        success_count = 0
        for src, dest in execution_plan:
            try:
                # Copy instead of move to preserve raw backups in case of mistakes
                shutil.copy2(src, dest)
                print(f"  [SUCCESS] Copied and renamed: {dest.name}")
                success_count += 1
            except Exception as e:
                print(f"  [ERROR] Failed to process {src.name}: {e}")
        print(f"\n[✔] Completed! Successfully organized {success_count}/{len(execution_plan)} assets into '{DEFAULT_ATTACHMENTS_DIR}/'.")

def main():
    print_banner()
    
    # Handle arguments
    args = sys.argv[1:]
    base_path = Path.cwd()
    
    if "--setup" in args or not (base_path / "raw_staging").exists():
        setup_directories(base_path)
        sys.exit(0)
        
    dry_run = True
    if "--execute" in args:
        dry_run = False
        
    # Get Class Name
    class_name = "Tench"
    for arg in args:
        if arg.startswith("--class="):
            class_name = arg.split("=")[1]
            
    print(f"Configuration:")
    print(f"  Target Submarine Class: {class_name}")
    print(f"  Execution Mode:         {'DRY-RUN (Safe)' if dry_run else 'REAL WRITE (Copy)'}")
    
    process_images(base_path, class_name, dry_run)

if __name__ == "__main__":
    main()
