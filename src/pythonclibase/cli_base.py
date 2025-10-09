#
# (c) 2025 Yoichi Tanibayashi
#
"""CLI base"""

import os
import readline

import blessed

from .mylogger import errmsg, get_logger


class CliBase:
    """CLI base class

    **使用法**
    このクラスを継承して、parse_line(), exec()をオーバライドする。
    """

    DEF_PROMPT_STR = "> "
    COMMENT_STR = "#"
    SPECIAL_COMMAND_PREFIX = ":"

    TMP_HISTFILE = "/tmp/history_file"

    HIST_LEN = 500

    def __init__(
        self,
        prompt_str: str = DEF_PROMPT_STR,
        onekey_mode=False,
        script_file: str | None = None,
        history_file: str = TMP_HISTFILE,
        debug=False,
    ):
        """Contractor."""
        self.__debug = debug
        self.__log = get_logger(self.__class__.__name__, self.__debug)
        self.__log.debug(
            "prompt_str=%a, onekey_mode=%s, history_file=%a, script_file=%a",
            prompt_str,
            onekey_mode,
            history_file,
            script_file,
        )

        self.prompt_str = prompt_str
        self.onekey_mode = onekey_mode

        if script_file:
            self.script_file = os.path.expanduser(
                os.path.expandvars(script_file)
            )
            self.__log.debug("script_file=%a", self.script_file)
        else:
            self.script_file = None

        self.history_file = history_file

        if self.onekey_mode:
            self.term = blessed.Terminal()
            self.history_file = ""
        else:
            self._setup_historyfile(self.history_file)

    def _setup_historyfile(self, history_file: str):
        """Set up history file."""
        self.__log.debug("history_file=%s", self.history_file)
        if not history_file:
            return

        self.history_file = os.path.expanduser(
            os.path.expandvars(self.history_file)
        )
        self.__log.debug("history_file=%a", self.history_file)

        try:
            readline.read_history_file(self.history_file)
            readline.set_history_length(self.HIST_LEN)
            self.__log.debug("hist_len=%s", readline.get_history_length())
            self.__log.debug(
                "cur_hist_len=%s", readline.get_current_history_length()
            )
        except FileNotFoundError:
            self.__log.debug("no history file: %s", self.history_file)
        except OSError:
            self.__log.warning(
                "invalid history file .. remove: %s", self.history_file
            )
            # ヒストリーファイルが壊れていると思われるので削除する。
            os.remove(self.history_file)
        except Exception as _e:
            self.__log.error("%s: %s", type(_e).__name__, _e)

    def _end(self):
        """End.

        **Important**
        Don't override
        """
        if self.history_file:
            self.__log.debug("save history: %s", self.history_file)
            try:
                readline.write_history_file(self.history_file)
            except Exception as _e:
                self.__log.error(f"{self.history_file!r}: {errmsg(_e)}")
        self.__log.debug("done")

    def main(self):
        """Main."""
        self.__log.debug("")

        self.start()

        try:
            if self.script_file:
                self._run_file(self.script_file)
            else:
                self._loop()
        finally:
            self.end()
            self._end()

    def start(self):
        """Start.

        **TO BE OVERRIDE**

        """
        print()
        print(f"* __package__: {__package__}")
        print(f"* __name__: {__name__}")
        print(f"* mode: {'onekey' if self.onekey_mode else 'line'}")
        print()

    def end(self):
        """Start.

        **TO BE OVERRIDE**

        """
        print("END")

    def parse_line(self, line: str) -> dict:
        """Parse line.

        **TO BE OVERRIDE**

        'line'の解析結果をdict型で返す。

        parsed_data['status']: True/False
        """
        try:
            parsed_data = {
                "numbers": [float(w) for w in line.split()],
                "status": 0,
            }
        except Exception as e:
            msg = errmsg(e)
            parsed_data = {
                "error": msg,
                "status": -1,
                "line": line,
            }

        self.__log.debug("parsed_data=%s", parsed_data)
        return parsed_data

    def exec(self, data: dict) -> dict:
        """Send line.

        **TO BE OVERRIDE**

        dict型の'data'を受け取り、処理を実行する。
        結果をdict型で返す。
        """
        self.__log.debug("data=%s", data)

        if len(data["numbers"]) >= 2:
            nums = data["numbers"]
            result_data = {
                "numbers": nums,
                "sum": sum(nums),
                "ave": sum(nums) / len(nums),
                "min": min(nums),
                "max": max(nums),
                "status": 0,
            }
        else:
            result_data = {
                "warning": "only one number",
                "status": 1,
                "data": data,
            }

        self.__log.debug("result_data=%s", result_data)
        return result_data

    def verify_result(self, result: dict) -> bool:
        """Verify the result.

        **TO BE OVERRIDE**

        """
        self.__log.debug("result=%s", result)
        return result["status"] == 0

    def print_result(self, result_data: dict):
        """Print result.

        **TO BE OVERRIDE**

        """
        self.__log.debug("result_data=%s", result_data)
        print(f"SUCCESS: {result_data}")

    def print_error(self, result_data: dict):
        """Print error.

        **TO BE OVERRIDE**

        """
        self.__log.debug("result_data=%s", result_data)
        print(f"ERROR: {result_data}")

    def _keyinput(self) -> str:
        """Key input."""
        self.__log.debug("(onekey_mode: %s)", self.onekey_mode)

        if self.onekey_mode:
            with self.term.cbreak():
                print(self.prompt_str, end="", flush=True)
                instr = self.term.inkey()
                if instr.is_sequence:
                    instr = instr.name
                if instr == "\x04":
                    raise EOFError("(onekey_mode)")
                return instr

        return input(self.prompt_str)

    def handle_special(self, line: str):
        """Handle special command."""
        self.__log.debug("line=%a", line)
        self.__log.info("**WIP**: Special comman.")
        return

    def process_line(self, line: str) -> bool:
        """Process the line."""
        self.__log.debug("line=%a", line)

        if not line:
            return True

        if not self.onekey_mode:
            line = line.strip()

            if line.startswith(self.COMMENT_STR):
                self.__log.debug("comment line: ignored")
                return True

            if line.startswith(self.SPECIAL_COMMAND_PREFIX):
                self.handle_special(line)
                return True

        _parsed_data = self.parse_line(line)
        self.__log.debug("parsed_data=%a", _parsed_data)
        if not _parsed_data:
            self.__log.error("parse error: ignored")
            return True

        if _parsed_data.get("status") != 0:
            self.print_error(_parsed_data)
            return True

        try:
            result = self.exec(_parsed_data)
            if self.verify_result(result):
                self.print_result(result)
            else:
                self.print_error(result)
        except Exception as _e:
            self.__log.warning(errmsg(_e))
            return False

        return True

    def _loop(self):
        """loop"""
        try:
            while True:
                # _line = input(self.prompt_str)
                _line = self._keyinput()

                if self.process_line(_line):
                    continue
                else:
                    break

        except EOFError as _e:
            print(" [EOF]")
            self.__log.debug(errmsg(_e))

        except KeyboardInterrupt as _e:
            print("^C")
            self.__log.debug(errmsg(_e))

    def _run_file(self, script_file=""):
        """Run command file."""
        if not script_file:
            script_file = self.script_file
        self.__log.debug("script_file=%a", self.script_file)
        if not script_file:
            return

        with open(script_file, "r") as f:
            for _line in f:
                if self.process_line(_line):
                    continue
                else:
                    break
