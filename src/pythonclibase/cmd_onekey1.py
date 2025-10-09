from .cli_base import CliBase
from .mylogger import get_logger


class OneKeyApp(CliBase):
    """CLI one key mode demo.

    位置文字入力するたびに、self.lineに文字を追加して、
    ENTERで、self.lineをクリアする。
    BACKSPACEで、位置文字削除もできる。
    """

    def __init__(self, script_file, debug=False):
        super().__init__(
            onekey_mode=True, script_file=script_file, debug=debug
        )
        self.__debug = debug
        self.__log = get_logger(self.__class__.__name__, self.__debug)
        self.__log.debug("")

        self.line = ""

    def parse_line(self, line: str) -> dict:
        _parsed_data = {"inkey": line, "status": 0}
        return _parsed_data

    def exec(self, data: dict) -> dict:
        inkey: str = data["inkey"]
        if inkey.startswith("KEY_"):
            _result_data = {"line": self.line, "EOL": False, "status": 0}
            if inkey == "KEY_ENTER":
                _result_data["EOL"] = True
                self.line = ""
                self.__log.debug("line=%a", self.line)
            if inkey == "KEY_BACKSPACE":
                self.line = self.line[:-1]
                _result_data["line"] = self.line
        else:
            self.line += inkey
            _result_data = {"line": self.line, "EOL": False, "status": 0}
        self.__log.debug("result_data=%s", _result_data)
        return _result_data

    def print_result(self, result_data: dict):
        if result_data["EOL"]:
            print()
        print(f"{result_data['line']}")
