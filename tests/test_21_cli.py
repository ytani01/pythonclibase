import pytest

CMD = "pythonclibase"
SUB_CMD = ["default"]


@pytest.fixture(autouse=True)
def setup_and_teardown():
    yield


class TestCli:
    """test sample programs"""

    @pytest.mark.parametrize(
        "cmd, opts, exp_stdout, exp_stderr, returncode",
        [
            (CMD, "", ["Usage", "Commands"] + SUB_CMD, "", 0),
            (CMD, "xxx", "", ["Usage", "Error"], 2),
        ],
    )
    def test_cli(
        self, cli_runner, cmd, opts, exp_stdout, exp_stderr, returncode
    ):
        """test common options"""
        cmdline = f"uv run {cmd} {opts}".strip()
        cli_runner.test_command(
            cmdline,
            opts,
            e_stdout=exp_stdout,
            e_stderr=exp_stderr,
            e_ret=returncode,
        )

    @pytest.mark.parametrize(
        "cmd, e_stdout, in_str, except_str, retcode",
        [
            (
                f"{CMD} {SUB_CMD[0]}",
                "> ",
                ["abc\n", "ABC XYZ\nあ い う\n", "\x04"],
                ["cba", "ZYX CBA", "う い あ", "result", "[EOF]"],
                0,
            ),
        ],
    )
    def test_cli_defualt(
        self, cli_runner, cmd, e_stdout, in_str, except_str, retcode
    ):
        inout = {"in": in_str, "out": except_str}
        cli_runner.test_interactive(
            cmd,
            e_stdout=e_stdout,
            in_out=inout,
            e_ret=retcode,
            terminate_flag=False,
        )
