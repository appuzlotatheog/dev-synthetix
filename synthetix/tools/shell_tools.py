from typing import Any
from .base import BaseTool
from ..sandbox.local import Sandbox
from rich.console import Console
from rich.prompt import Confirm

console = Console()

class ShellTool(BaseTool):
    def __init__(self, sandbox: Sandbox, safe_mode: bool = True):
        self.sandbox = sandbox
        self.safe_mode = safe_mode

    @property
    def name(self) -> str:
        return "shell_execute"

    @property
    def description(self) -> str:
        return "Executes a shell command. Args: command (str)"

    def run(self, command: str) -> str:
        if self.safe_mode:
            console.print(f"\n[bold yellow]Agent wants to run:[/bold yellow] [green]{command}[/green]")
            if not Confirm.ask("Allow execution?"):
                return "Execution denied by user."

        exit_code, stdout, stderr = self.sandbox.run_command(command)
        
        output = []
        if stdout:
            output.append(f"STDOUT:\n{stdout}")
        if stderr:
            output.append(f"STDERR:\n{stderr}")
        
        return f"Exit Code: {exit_code}\n" + "\n".join(output)
