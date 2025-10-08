#
# (c) 2025 Yoichi Tanibayashi
#
"""CLI base"""

import os
import readline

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
        history_file: str = TMP_HISTFILE,
        script_file: str | None = None,
        debug=False,
    ):
        """Contractor."""
        self.__debug = debug
        self.__log = get_logger(self.__class__.__name__, self.__debug)
        self.__log.debug(
            "prompt_str=%a, history_file=%a, script_file=%a",
            prompt_str,
            history_file,
            script_file,
        )

        self.prompt_str = prompt_str

        self.history_file = os.path.expanduser(
            os.path.expandvars(history_file)
        )
        self.__log.debug("history_file=%a", self.history_file)

        if script_file:
            self.script_file = os.path.expanduser(
                os.path.expandvars(script_file)
            )
            self.__log.debug("script_file=%a", self.script_file)
        else:
            self.script_file = None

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

    def main(self):
        """Main."""
        self.__log.debug("")
        try:
            if self.script_file:
                self.run_file(self.script_file)
            else:
                self.loop()
        finally:
            self.end()

    def end(self):
        """End."""
        self.__log.debug("save history: %s", self.history_file)
        try:
            readline.write_history_file(self.history_file)
        except Exception as _e:
            self.__log.error(f"{self.history_file!r}: {errmsg(_e)}")
        self.__log.debug("done")

    def exec(self, line: str) -> str:
        """Send line.
        **TO BE OVERRIDE**

        エラー時には、""(空文字列)を返すようにすること。
        """
        self.__log.debug("line=%a", line)

        result_str = line[::-1]  # 文字列反転(just an example)
        self.__log.debug("result_str=%a")

        return result_str

    def parse_line(self, line: str) -> str:
        """Parse line.
        **TO BE OVERRIDE**
        """
        self.__log.debug("line=%a", line)
        return line

    def handle_special(self, line: str):
        """Handle special command."""
        self.__log.debug("line=%a", line)
        self.__log.info("**WIP**: Special comman.")
        return

    def process_line(self, line: str):
        """Process the line."""
        self.__log.debug("line=%a", line)

        if not line:
            return True

        line = line.strip()

        if line.startswith(self.COMMENT_STR):
            self.__log.debug("comment line: ignored")
            return True

        if line.startswith(self.SPECIAL_COMMAND_PREFIX):
            self.handle_special(line)
            return True

        _parsed_line = self.parse_line(line)
        self.__log.debug("parsed_line=%a", _parsed_line)
        if not _parsed_line:
            self.__log.warning("parse error: ignored")
            return True

        try:
            result = self.exec(_parsed_line)
            if not result:
                print("[ERROR]")
            else:
                print(f"result = {result!r}")
        except Exception as _e:
            self.__log.warning(errmsg(_e))
            return False

        return True

    def loop(self):
        """loop"""
        try:
            while True:
                try:
                    _line = input(self.prompt_str)
                except EOFError as _e:
                    print(" [EOF]")
                    self.__log.debug(errmsg(_e))
                    break

                if self.process_line(_line):
                    continue
                else:
                    break

        except KeyboardInterrupt as _e:
            print("^C")
            self.__log.debug(errmsg(_e))

    def run_file(self, script_file=""):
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
