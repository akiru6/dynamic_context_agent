# multi_tool_agent/tools/__init__.py

from .file_reader import read_project_file
from .printer import print_1, print_2, print_3, print_4, print_5

# A convenient list to grab all tools at once
all_tools = [
    read_project_file,
    print_1,
    print_2,
    print_3,
    print_4,
    print_5
]