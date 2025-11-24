import typer
from scia.commands.new_cmd import new
from scia.commands.rescan_cmd import rescan
from scia.commands.wire_cmd import wire

app = typer.Typer(no_args_is_help=True)

app.command(name="new")(new)
app.command(name="rescan")(rescan)
app.command(name="wire")(wire)
