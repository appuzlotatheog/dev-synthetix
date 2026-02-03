import typer
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.live import Live
from rich.markdown import Markdown
from rich.spinner import Spinner

from .sandbox.local import Sandbox
from .tools.file_tools import ReadFileTool, WriteFileTool, ListFilesTool, ListProjectFilesTool
from .tools.shell_tools import ShellTool
from .memory.context import Memory
from .agent.executor import AgentExecutor

load_dotenv()

app = typer.Typer(help="Synthetix: Your Autonomous Coding Agent")
console = Console()

def get_agent(safe_mode: bool = True):
    sandbox = Sandbox()
    tools = [
        ReadFileTool(),
        WriteFileTool(),
        ListFilesTool(),
        ListProjectFilesTool(),
        ShellTool(sandbox, safe_mode=safe_mode)
    ]
    memory = Memory()
    return AgentExecutor(tools, memory)

@app.command()
def chat(safe: bool = typer.Option(True, "--safe/--unsafe", help="Enable or disable safe mode")):
    """
    Start an interactive chat session with Synthetix.
    """
    agent = get_agent(safe_mode=safe)
    
    console.print(Panel.fit(
        "[bold blue]Dev-Synthetix AI[/bold blue]\n[italic]Ready to help you code.[/italic]",
        border_style="green"
    ))

    while True:
        try:
            user_input = console.input("\n[bold cyan]You > [/bold cyan]")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            with console.status("[bold yellow]Synthetix is thinking...[/bold yellow]", spinner="dots"):
                answer, thought = agent.run(user_input)
            
            console.print(Panel(Markdown(f"### Thought\n{thought}\n\n### Response\n{answer}"), title="Synthetix", border_style="blue"))
            
        except KeyboardInterrupt:
            break

@app.command()
def run(
    task: str = typer.Argument(..., help="The task for the agent to perform"),
    safe: bool = typer.Option(True, "--safe/--unsafe", help="Enable or disable safe mode")
):
    """
    Run a single task and exit.
    """
    agent = get_agent(safe_mode=safe)
    
    with console.status(f"[bold yellow]Running task: {task}[/bold yellow]"):
        answer, thought = agent.run(task)
    
    console.print(Panel(Markdown(f"### Thought\n{thought}\n\n### Response\n{answer}"), title="Task Result", border_style="blue"))

if __name__ == "__main__":
    app()
