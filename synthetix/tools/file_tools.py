import os
from typing import Any
from .base import BaseTool
from ..utils import list_project_files

class ReadFileTool(BaseTool):
    @property
    def name(self) -> str:
        return "read_file"

    @property
    def description(self) -> str:
        return "Reads the content of a file. Args: path (str)"

    def run(self, path: str) -> str:
        try:
            with open(path, 'r') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file {path}: {str(e)}"

class WriteFileTool(BaseTool):
    @property
    def name(self) -> str:
        return "write_file"

    @property
    def description(self) -> str:
        return "Writes content to a file. Args: path (str), content (str)"

    def run(self, path: str, content: str) -> str:
        try:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, 'w') as f:
                f.write(content)
            return f"Successfully wrote to {path}"
        except Exception as e:
            return f"Error writing to file {path}: {str(e)}"

class ListFilesTool(BaseTool):
    @property
    def name(self) -> str:
        return "list_files"

    @property
    def description(self) -> str:
        return "Lists files in a directory. Args: path (str, default='.')"

    def run(self, path: str = ".") -> str:
        try:
            files = os.listdir(path)
            return "\n".join(files)
        except Exception as e:
            return f"Error listing files in {path}: {str(e)}"

class ListProjectFilesTool(BaseTool):
    @property
    def name(self) -> str:
        return "list_project_files"

    @property
    def description(self) -> str:
        return "Lists all files in the project, respecting .gitignore. Args: root_dir (str, default='.')"

    def run(self, root_dir: str = ".") -> str:
        try:
            files = list_project_files(root_dir)
            return "\n".join(files)
        except Exception as e:
            return f"Error listing project files: {str(e)}"
