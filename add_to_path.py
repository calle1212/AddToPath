#!/usr/bin/env python3
r"""
AddToPathUtil - A utility to create batch file wrappers in your Scripts folder
for easy access to scripts from anywhere in the system.

Usage:
    python add_to_path.py <script_path> [batch_name]
    
Examples:
    python add_to_path.py C:\Users\{username}\dev\my_script.py
    python add_to_path.py C:\Users\{username}\dev\my_script.py mytool
    python add_to_path.py C:\Users\{username}\dev\script.js
"""

import os
import sys
import argparse
from pathlib import Path


SCRIPT_FOLDER = Path(r"C:\Users\{username}\Scripts")


def get_script_runner(script_path: Path) -> tuple[str, str]:
    """
    Determine the appropriate command to run a script based on its extension.
    
    Returns:
        tuple: (command_prefix, script_path_str)
    """
    ext = script_path.suffix.lower()
    
    if ext == '.py':
        return 'python', str(script_path)
    elif ext == '.js':
        return 'node', str(script_path)
    elif ext == '.ps1':
        return 'powershell', f'-ExecutionPolicy Bypass -File "{script_path}"'
    elif ext == '.sh':
        return 'bash', str(script_path)
    elif ext == '.exe':
        return '', str(script_path)
    elif ext == '.bat' or ext == '.cmd':
        return 'call', str(script_path)
    else:
        # Default: try to execute directly (might work for some file types)
        return '', str(script_path)


def create_batch_wrapper(script_path: Path, batch_name: str = None) -> Path:
    """
    Create a batch file wrapper in the Scripts folder.
    
    Args:
        script_path: Path to the script to wrap
        batch_name: Optional name for the batch file (without .bat extension)
                    If not provided, uses the script's name without extension
    
    Returns:
        Path to the created batch file
    """
    # Validate script exists
    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")
    
    # Ensure Scripts folder exists
    SCRIPT_FOLDER.mkdir(parents=True, exist_ok=True)
    
    # Determine batch file name
    if batch_name is None:
        batch_name = script_path.stem
    
    batch_file = SCRIPT_FOLDER / f"{batch_name}.bat"
    
    # Get the appropriate command to run the script
    cmd_prefix, script_arg = get_script_runner(script_path)
    
    # Create batch file content
    # Use absolute path for the script to ensure it works from anywhere
    abs_script_path = script_path.resolve()
    
    if cmd_prefix:
        if cmd_prefix == 'powershell':
            # PowerShell needs arguments passed after the script path
            batch_content = f'@echo off\npowershell -ExecutionPolicy Bypass -File "{abs_script_path}" %*\n'
        elif cmd_prefix == 'call':
            batch_content = f'@echo off\ncall "{abs_script_path}" %*\n'
        else:
            # For python, node, bash, etc. - pass arguments after script path
            batch_content = f'@echo off\n{cmd_prefix} "{abs_script_path}" %*\n'
    else:
        # For executables and unknown types - pass arguments directly
        batch_content = f'@echo off\n"{abs_script_path}" %*\n'
    
    # Write batch file
    batch_file.write_text(batch_content, encoding='utf-8')
    
    return batch_file


def main():
    parser = argparse.ArgumentParser(
        description='Create a batch file wrapper in your Scripts folder for easy PATH access',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    parser.add_argument(
        'script_path',
        type=Path,
        help='Path to the script you want to add to PATH'
    )
    parser.add_argument(
        'batch_name',
        nargs='?',
        default=None,
        help='Optional name for the batch file (defaults to script name)'
    )
    
    args = parser.parse_args()
    
    try:
        batch_file = create_batch_wrapper(args.script_path, args.batch_name)
        print(f"[OK] Created batch file: {batch_file}")
        print(f"  You can now run '{batch_file.stem}' from anywhere!")
    except Exception as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

