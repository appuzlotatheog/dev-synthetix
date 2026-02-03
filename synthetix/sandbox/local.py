import subprocess
import os
from typing import Tuple

class Sandbox:
    """
    Abstracted execution layer. 
    Currently implements local execution, but can be extended for Docker.
    """
    def __init__(self, workdir: str = None):
        self.workdir = workdir or os.getcwd()

    def run_command(self, command: str) -> Tuple[int, str, str]:
        """
        Runs a shell command and returns (exit_code, stdout, stderr).
        """
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=self.workdir
        )
        stdout, stderr = process.communicate()
        return process.returncode, stdout, stderr

    def set_workdir(self, path: str):
        if os.path.isabs(path):
            self.workdir = path
        else:
            self.workdir = os.path.abspath(os.path.join(self.workdir, path))
