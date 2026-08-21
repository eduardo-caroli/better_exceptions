from typing import List, TypeVar, Dict
from collections.abc import Container

def check_options(options: List, item, options_name: str = "options"):
    """
    Checks if item is in options. If not, raises informative ValueError
    """
    if item not in options:
        raise ValueError(
            f"Avalilable {options_name} are {options}."
            f"Got {item} instead"
        )
        
def check_kwargs(required: List[str], provided: List[str], strict=False):
    """
    Checks provided kwargs against required ones.
    Raises ValueError if any required kwarg is missing from required kwargs.
    If strict, raises ValueError if any non-required kwarg is provided
    """
    provided = set(provided)
    required = set(required)
    if not provided.intersection(required) == required:
        missing = required - provided
        raise ValueError(
            f"Missing required kwargs: {required}"
        )
    if strict:
        extra=provided - required
        if extra:
            raise ValueError(
                f"Extra kwargs provided: {extra}"
            )


def check_pertinence(item, container: Container, container_name: str, verbose=False):
    if item in container:
        return
    if verbose:
        raise ValueError(f"{container_name} ({container}) should contain {item}")
    else:
        raise ValueError(f"{container_name} should contain {item}")
