import pytest

CMD = "pythonclibase"
SUB_CMD = ["cli"]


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
    def test_command(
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
        "cmd, e_stdout, in_str, exp_str, e_ret",
        [
            (
                f"{CMD} {SUB_CMD[0]}",
                "> ",
                ["abc\n", "ABC XYZ\nあ い う\n", "\x04"],
                ["result", "CBA", "ZYX CBA", "う い あ", "[EOF]"],
                0,
            ),
            (
                f"{CMD} {SUB_CMD[0]} -o",
                "> ",
                ["a", "あ", "\n", "\x04"],
                [
                    "result = 'A'",
                    "result = 'あ'",
                    "result = 'RETNE_YEK'",
                    "[EOF]",
                ],
                0,
            ),
        ],
    )
    def test_cli(self, cli_runner, cmd, e_stdout, in_str, exp_str, e_ret):
        in_out = {"in": in_str, "out": exp_str}
        cli_runner.test_interactive(
            cmd,
            e_stdout=e_stdout,
            in_out=in_out,
            e_ret=e_ret,
            terminate_flag=False,
        )
