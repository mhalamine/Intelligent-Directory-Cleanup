# Intelligent Directory Cleanup

A Python script that uses local AI (via Ollama) to intelligently categorize and organize files in your directory.

## Features

- **AI-Powered Sorting**: Uses `qwen2.5:0.5b` (via Ollama) to categorize files based on their names and inferred content.
- **Dry Run Mode**: By default, it only suggests moves without changing anything, ensuring safety.
- **Extensible Categories**: easily customizable list of target folders.
- **Batch Processing**: (Planned) Can be optimized to handle large numbers of files efficiently.

## Prerequisites

1.  **Python 3.8+**
2.  **Ollama**: You need to have Ollama installed and running.
    - [Download Ollama](https://ollama.com/download)
    - Pull the required model:
      ```bash
      ollama pull qwen2.5:0.5b
      ```

## Installation

1.  Clone this repository or navigate to the project directory.

2.  Create a virtual environment:
    ```bash
    python3 -m venv venv
    ```

3.  Activate the environment:
    ```bash
    source venv/bin/activate
    ```

4.  Install dependencies:
    ```bash
    pip install ollama
    ```

## Usage

1.  **Configure Source Directory**:
    Open `directory-cleanup.py` and check the `SOURCE_DIR` variable. By default, it targets `~/Downloads`.
    ```python
    SOURCE_DIR = os.path.expanduser("~/Downloads")
    ```

2.  **Run the script**:
    ```bash
    python directory-cleanup.py
    ```

3.  **Review Suggestions**:
    The script will print out proposed moves:
    ```text
    👀 Scanning 5 files on Downloads...
    👉 Suggest: Move 'image.png'  -->  📁 Images/
    👉 Suggest: Move 'invoice.pdf'  -->  📁 Documents/
    ```

4.  **Apply Changes**:
    To actually move the files, open `directory-cleanup.py` and uncomment the lines in the `perform_move` function:
    ```python
    # if not os.path.exists(target_dir):
    #     os.makedirs(target_dir)
    # shutil.move(source_path, target_path)
    ```

## Customization

You can modify the `CATEGORIES` list in `directory-cleanup.py` to change the destination folders:
```python
CATEGORIES = [
    "Images", "Documents", "Screenshots", "Installers", 
    "Code", "Archives", "Work", "Misc", "Study", "Music", "Videos", "Books"
]
```
