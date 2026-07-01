import typer

from mentor_cli.commands.chat import app as chat_app
from mentor_cli.commands.explain import app as explain_app
from mentor_cli.commands.review import app as review_app
from mentor_cli.commands.roadmap import app as roadmap_app

app = typer.Typer(
    name="mentor",
    help="MentorOS - AI Engineering Mentor",
    no_args_is_help=True,
)

app.add_typer(chat_app, name="chat")
app.add_typer(explain_app, name="explain")
app.add_typer(review_app, name="review")
app.add_typer(roadmap_app, name="roadmap")


@app.command()
def version():
    """Display MentorOS version."""
    typer.echo("MentorOS v0.1.0")


if __name__ == "__main__":
    app()