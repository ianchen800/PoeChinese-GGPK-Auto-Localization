# PoeChinese GGPK Auto Localization
A lightweight Python automation utility designed to streamline the localization process for Path of Exile. 

## Motivation
The localization of game assets often requires manual interaction with CLI tools, involving repetitive entry of deep file paths. This project was created to:
1. **Eliminate Human Error**: Automate the path-feeding process to prevent typos.
2. **Improve Workflow**: Reduce a multi-step manual task to a single click.
3. **Decouple Configuration**: Separate environment-specific paths from the logic using a configuration layer.

## Features
- **Automated Hooking**: Automatically passes the game's `.ggpk` path as an argument to the localization executable.
- **Dynamic Configuration**: Generates and reads from a `config.json` file, allowing easy path updates without touching the source code.
- **Robust Error Handling**: Validates the existence of files and directories before execution to ensure system stability.
- **Cross-Process Management**: Uses Python's `subprocess` module to manage external execution and handle return codes.

## Installation & Usage
### Prerequisites
- Python 3.x
- Windows OS (Batch/EXE compatibility)
- PoeChinese3_win-x64.exe from https://github.com/aianlinb/LibGGPK3/releases

### How to use
`python3 poechinese_ggpk_auto_local.py`