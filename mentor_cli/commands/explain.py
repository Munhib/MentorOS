import typer

app = typer.Typer()


@app.callback(invoke_without_command=True)
def explain():
    typer.echo("Explain service coming soon...")