import typer
from rich.console import Console

app = typer.Typer()
console = Console()


@app.callback(invoke_without_command=True)
def chat():
    """
    Start an interactive chat session.
    """

    console.print("[bold cyan]MentorOS[/bold cyan]")
    console.print("AI provider not connected yet.")