import typer

app = typer.Typer()


@app.callback(invoke_without_command=True)
def review():
    typer.echo("Review service coming soon...")