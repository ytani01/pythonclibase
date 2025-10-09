import click

from . import CliBase, __package__, __version__, click_common_opts, get_logger


@click.group(invoke_without_command=True)
@click_common_opts(__version__)
def main(ctx, debug):
    """CLI top."""
    command_name = ctx.command.name
    __log = get_logger(__name__, debug)
    __log.debug("command_name=%a", command_name)

    sub_command_name = ctx.invoked_subcommand
    if sub_command_name:
        __log.debug("sub command = %s", sub_command_name)
    else:
        click.echo(f"\nThis is '{__package__}.{command_name}()'\n")
        click.echo(ctx.get_help())


@main.command()
@click.option(
    "--onekey/--line",
    "-o",
    is_flag=True,
    default=False,
    show_default=True,
    help="one key mode",
)
@click.option("--script_file", "-s", type=str, default="", help="script file")
@click_common_opts(__version__)
def cli(ctx, onekey, script_file, debug):
    """CliBase behavior."""
    command_name = ctx.command.name
    __log = get_logger(__name__, debug)
    __log.debug(
        "command name=%a, onekey=%s, script_file=%a",
        command_name,
        onekey,
        script_file,
    )

    app = CliBase(onekey_mode=onekey, script_file=script_file, debug=debug)
    app.main()
