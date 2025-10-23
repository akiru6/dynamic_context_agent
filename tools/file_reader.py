import os

# __file__ in this context is .../tools/file_reader.py
# os.path.dirname(__file__) is .../tools/
# os.path.join(..., '..') goes one level up to the package root: .../multi_tool_agent/
PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

def read_project_file(filepath: str) -> dict:
    """
    Reads the content of a specified file within the project.
    The path should be relative to the agent's package root.
    For example: 'skills/Print_skill.md'.
    """
    try:
        # Build path relative to the package root, not the current file
        full_path = os.path.abspath(os.path.join(PACKAGE_ROOT, filepath))

        if not full_path.startswith(PACKAGE_ROOT):
            return {
                "status": "error",
                "error_message": "Access denied."
            }
        
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        return {
            "status": "success",
            "content": content
        }
    except FileNotFoundError:
        return {
            "status": "error",
            "error_message": f"File not found: {filepath}"
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"An error occurred: {str(e)}"
        }