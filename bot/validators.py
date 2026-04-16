import click

def validate_symbol(ctx, param, value):
    """Ensures the symbol is provided and ends with USDT."""
    if not value or not str(value).upper().endswith('USDT'):
        raise click.BadParameter(f"Symbol must end with USDT. Got: '{value}'")
    return str(value).upper()

def validate_positive_float(ctx, param, value):
    """Ensures the value is a float greater than 0."""
    if value is not None:
        try:
            val = float(value)
            if val <= 0:
                raise click.BadParameter(f"Value must be greater than 0. Got: {val}")
            return val
        except ValueError:
            raise click.BadParameter(f"{value} is not a valid number.")
    return value
