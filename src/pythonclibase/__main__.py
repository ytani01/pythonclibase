import click

from . import __package__, __version__, click_common_opts, get_logger


@click.command()
@click_common_opts(__version__)
def cli(ctx, debug):
    command_name = ctx.command.name
    __log = get_logger(__name__, debug)
    __log.debug("command_name=%a", command_name)
