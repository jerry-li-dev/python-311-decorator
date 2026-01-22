from __future__ import annotations

from functools import wraps
from inspect import signature
from typing import Any, Callable, ParamSpec, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")


class DictStrIntTypeError(TypeError):
    """Raised when an argument is not a dict[str, int] as required."""


def _is_dict_str_int(value: Any) -> bool:
    if not isinstance(value, dict):
        return False
    for k, v in value.items():
        if not isinstance(k, str):
            return False
        # "Whole number values" are interpreted as int (exclude bool, which is a subclass of int).
        if not isinstance(v, int) or isinstance(v, bool):
            return False
    return True


def require_dict_str_int(
    *,
    arg_name: str | None = None,
    allow_subclasses: bool = True,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Decorator enforcing that a target argument is a dict[str, int].

    Default behavior:
      - If arg_name is provided, validate that named argument.
      - Else, validate the first user-supplied argument after binding
        (supports both positional and keyword calls).

    Notes:
      - bool is rejected even though bool is a subclass of int.
      - If allow_subclasses is False, exact dict type is required (rarely needed).
    """

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        sig = signature(fn)

        @wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            bound = sig.bind_partial(*args, **kwargs)
            bound.apply_defaults()

            if arg_name is not None:
                if arg_name not in bound.arguments:
                    raise DictStrIntTypeError(
                        f"{fn.__name__}: missing required argument '{arg_name}' to validate"
                    )
                candidate = bound.arguments[arg_name]
                target_label = arg_name
            else:
                # Validate the first bound argument (common signature: fn(payload: dict[str,int], ...))
                if not bound.arguments:
                    raise DictStrIntTypeError(f"{fn.__name__}: no arguments provided to validate")
                target_label, candidate = next(iter(bound.arguments.items()))

            if not allow_subclasses and type(candidate) is not dict:
                raise DictStrIntTypeError(
                    f"{fn.__name__}: argument '{target_label}' must be exactly dict[str, int], "
                    f"got {type(candidate).__name__}"
                )

            if not _is_dict_str_int(candidate):
                raise DictStrIntTypeError(
                    f"{fn.__name__}: argument '{target_label}' must be dict[str, int] "
                    f"(string keys, int values, bool not allowed)"
                )

            return cast(Callable[P, R], fn)(*args, **kwargs)

        return wrapper

    return decorator
