from importlib.metadata import version as get_version

from .cli_base import CliBase
from .click_utils import click_common_opts
from .mylogger import errmsg, get_logger

if __package__:
    __version__ = get_version(__package__)
else:
    __version__ = "_._._"


__all__ = [
    "__package__",
    "__version__",
    "click_common_opts",
    "get_logger",
    "errmsg",
    "CliBase",
]
