from typing import Any
from typing import Annotated
from simplibs.rules import build_typing_rule
from simplibs.rules import for_each


def tuple_of(item_rule: Any) -> Any:
    """Validated type for a tuple whose every item satisfies a given rule.

    Init Params:
        item_rule (Rule | type | Annotated): Rule, plain type or validated
            type that every single item must satisfy.

    Validation pipeline:
        1. Value must be of type `tuple`.
        2. Every item must satisfy `item_rule`.

    Detailed description:
        `item_rule` is applied to each item individually (see `for_each`) —
        if validation fails for a single item, validation of the whole
        tuple fails. It may be a Rule (arbitrarily composed via `&`, `|`,
        `~`), a plain type such as `int`, or another validated type such as
        `int_positive`; the latter two are turned into a rule with
        `build_typing_rule`. A bare callable (e.g. a lambda) is rejected
        with a `ParamError` — wrap it in `user_rule` first.

    Example:
        PositiveIntTuple = tuple_of(int_positive)

        @validate_call
        def register(scores: PositiveIntTuple): ...
    """
    return Annotated[tuple, for_each(build_typing_rule(item_rule))]
