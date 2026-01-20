import os
import shutil
import ollama

# Configuration
SOURCE_DIR = os.path.expanduser("~/Downloads")
# Define the categories (folders) you want the AI to sort into
CATEGORIES = [
    "Images", "Documents", "Screenshots", "Installers", 
    "Code", "Archives", "Work", "Misc", "Study", "Music", "Videos", "Books"
]

PROMPT_TEMPLATE = 'Categorize this file: "{filename}"'

def scan_files(directory):
    """Lists all files in the directory, ignoring hidden files and folders."""
    files = []
    for f in os.listdir(directory):
        if not f.startswith('.') and os.path.isfile(os.path.join(directory, f)):
            files.append(f)
    return files

def suggest_cleanup(file_list):
    if not file_list:
        print("🎉 Downloads is already clean!")
        return

    print(f"👀 Scanning {len(file_list)} files on Downloads...")

    # Define the tool (function) the model can "call"
    tools = [
        {
            'type': 'function',
            'function': {
                'name': 'organize_file',
                'description': 'Categorize a file into a folder based on its name, extension and if possible content',
                'parameters': {
                    'type': 'object',
                    'properties': {
                        'filename': {
                            'type': 'string',
                            'description': 'The name of the file being moved',
                        },
                        'folder': {
                            'type': 'string',
                            'description': 'The target folder category',
                            'enum': CATEGORIES, 
                        },
                    },
                    'required': ['filename', 'folder'],
                },
            },
        }
    ]

    # We process files in batches to avoid overwhelming the context window
    # Simple loop for demonstration (can be batched for speed)
    for filename in file_list:
        response = ollama.chat(
            model='qwen2.5:0.5b',
            messages=[{'role': 'user', 'content': PROMPT_TEMPLATE.format(filename=filename)}],
            tools=tools,
        )

        # Check if the model decided to call the function
        if response['message'].get('tool_calls'):
            for tool in response['message']['tool_calls']:
                function_args = tool['function']['arguments']
                target_folder = function_args.get('folder')
                target_file = function_args.get('filename') # Sometimes model corrects typos, rarely
                
                # Fallback if model doesn't return filename
                if not target_file: target_file = filename

                perform_move(target_file, target_folder)
        else:
            print(f"❓ Could not categorize: {filename}")

def perform_move(filename, folder):
    """
    Executes the move. 
    CURRENTLY IN DRY RUN MODE.
    """
    source_path = os.path.join(SOURCE_DIR, filename)
    target_dir = os.path.join(SOURCE_DIR, folder)
    target_path = os.path.join(target_dir, filename)

    # 1. Visual Suggestion (Dry Run)
    print(f"👉 Suggest: Move '{filename}'  -->  📁 {folder}/")

    # 2. UNCOMMENT BELOW TO ACTUALLY MOVE FILES
    # if not os.path.exists(target_dir):
    #     os.makedirs(target_dir)
    # shutil.move(source_path, target_path)

if __name__ == "__main__":
    files = scan_files(SOURCE_DIR)
    suggest_cleanup(files)