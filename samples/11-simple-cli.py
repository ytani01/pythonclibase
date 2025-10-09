import click

from pythonclibase import CliBase, click_common_opts, errmsg


class MulApp(CliBase):
    """CLI App

    add 2 numbers
    """

    def exec(self, data: dict):
        try:
            nums = data["numbers"]
            if len(nums) == 2:
                ans = nums[0] * nums[1]
                result_data = {
                    "answer": ans,
                    "status": 0,
                }
            else:
                raise Exception("There must be two numbers.")
        except Exception as e:
            result_data = {"status": 1, "error": errmsg(e)}
        return result_data


@click.command()
@click_common_opts()
def main(ctx, debug):
    """Main."""
    if debug:
        click.echo(f"command name: {ctx.command.name}")

    app = MulApp(debug=debug)
    app.main()


if __name__ == "__main__":
    main()
