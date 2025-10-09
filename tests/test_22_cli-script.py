import os

import pytest

CMD = "pythonclibase"
SUB_CMD = ["cli"]

SCRIPT_FILE = "sample_scriopt.txt"


@pytest.fixture(autouse=True)
def setup_and_teardown():
    test_script = r"""
1 2 3
"""
    with open(SCRIPT_FILE, "w") as f:
        f.write(test_script)

    yield

    os.remove(SCRIPT_FILE)


class TestCliScript:
    """test sample programs"""

    @pytest.mark.parametrize(
        "cmd, script, exp_stdout, returncode",
        [
            (
                f"{CMD} {SUB_CMD[0]}",
                SCRIPT_FILE,
                [
                    "'numbers': [1.0, 2.0, 3.0]",
                    "'sum': 6.0",
                    "'ave': 2.0",
                    "'min': 1.0",
                    "'max': 3.0",
                ],
                0,
            ),
        ],
    )
    def test_cli_script(
        self, cli_runner, cmd, script, exp_stdout, returncode
    ):
        """test common options"""
        cmdline = f"uv run {cmd}".strip()
        opts = f"-s {script}"
        cli_runner.test_command(
            cmdline,
            opts,
            e_stdout=exp_stdout,
            e_ret=returncode,
        )
