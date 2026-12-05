"""CLI entry point for the demo."""


def main() -> None:
    """Delegate to the FlowVane CLI after the demo model is registered."""
    import click
    from typer.main import get_command

    from flowvane.cli import cli, main as flowvane_main
    from apflow_demo.cli.users import users_app

    group = cli()
    group.add_command(get_command(users_app()), name="users")

    @click.command(name="serve")
    def serve() -> None:
        from apflow_demo.cli.serve import serve_app

        serve_app()

    group.add_command(serve)

    flowvane_main()
