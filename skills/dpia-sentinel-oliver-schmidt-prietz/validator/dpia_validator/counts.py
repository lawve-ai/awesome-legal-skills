"""Read a count from the head. A whole number written as 1.0 is the whole number 1
(YAML and JSON both let it through the schema); a bool is never a count."""


def whole_number(value):
    """The int for an int or an integral float (1.0); None for anything else."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return None
