import click

@click.command()
@click.option("--brightness", "-b",
              help="Level of brightness",
              type=click.IntRange(0,10), default=10)
@click.option("--lightmode", "-l", type=click.IntRange(0,6),
              help="The mode of the light", default=5)
@click.option("--speed", "-s", type=click.IntRange(0,2), default = 1,
              help="Speed at which the colour changes")
@click.argument("colours", nargs=-1, required=True )