# AddToPathUtil

A simple utility tool for Windows that creates batch file wrappers in your Scripts folder, making your scripts accessible from anywhere in the system via PATH.

## Setup

Your Scripts folder (`C:\Users\{username}\Scripts`) should already be in your PATH. This tool creates `.bat` files there that point to your actual scripts.

## Usage

```bash
python add_to_path.py <script_path> [batch_name]
```

### Examples

```bash
# Add a Python script (batch file will be named 'my_script.bat')
python add_to_path.py C:\Users\{username}\dev\my_script.py

# Add a Python script with a custom batch name
python add_to_path.py C:\Users\{username}\dev\my_script.py mytool

# Add a Node.js script
python add_to_path.py C:\Users\{username}\dev\script.js

# Add a PowerShell script
python add_to_path.py C:\Users\{username}\dev\script.ps1
```

## Supported Script Types

The utility automatically detects and handles:
- `.py` - Python scripts (runs with `python`)
- `.js` - Node.js scripts (runs with `node`)
- `.ps1` - PowerShell scripts (runs with `powershell`)
- `.sh` - Bash scripts (runs with `bash`)
- `.exe` - Executables (runs directly)
- `.bat` / `.cmd` - Batch files (calls with `call`)
- Other extensions - Attempts to run directly

## How It Works

1. You provide the path to your script
2. The utility creates a `.bat` file in `C:\Users\CH98\Scripts`
3. The batch file contains a command that runs your original script
4. Since Scripts is in your PATH, you can now run the batch file name from anywhere!

## Example Workflow

```bash
# Create a Python script
echo print("Hello, World!") > C:\Users\{username}\dev\hello.py

# Add it to PATH
python add_to_path.py C:\Users\{username}\dev\hello.py

# Now you can run it from anywhere!
hello
# Output: Hello, World!
```

