import click

from . import __package__, __version__, click_common_opts, get_logger


@click.group(invoke_without_command=True)
@click_common_opts(__version__)
def cli(ctx, debug):
    """CLI top."""
    command_name = ctx.command.name
    __log = get_logger(__name__, debug)
    __log.debug("command_name=%a", command_name)

    sub_command_name = ctx.invoked_subcommand
    if sub_command_name:
        __log.debug("sub command = %s", sub_command_name)
    else:
        click.echo(ctx.get_help())


@cli.command()
@click_common_opts(__version__)
def sub1(ctx, debug):
    """Sub-command #1."""
    command_name = ctx.command.name
    __log = get_logger(__name__, debug)
    __log.debug("command name=%a", command_name)

    click.echo(f"  {command_name}")
    click.echo(f"  {__package__}")
