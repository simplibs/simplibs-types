from typing import Any
from typing import Annotated
from simplibs.rules import build_typing_rule
from simplibs.rules import for_each_value


def dict_values_of(value_rule: Any) -> Any:
    """Validated type for a dictionary whose every value satisfies a given rule.

    Init Params:
        value_rule (Rule | type | Annotated): Rule, plain type or validated
            type that every single value of the dictionary must satisfy.

    Validation pipeline:
        1. Value must be of type `dict`.
        2. Every value of the dictionary must satisfy `value_rule`.

    Detailed description:
        `value_rule` is applied to each value individually (see `for_each_value`) —
        if validation fails for a single value, validation of the whole
        dictionary fails. It may be a Rule, a plain type such as `str`, or
        another validated type such as `str_slug`; the latter two are turned
        into a rule with `build_typing_rule`. A bare callable (e.g. a lambda)
        is rejected with a `ParamError` — wrap it in `user_rule` first.
        The other side of the pairs (the keys) is not checked.

    Example:
        Scores = dict_values_of(int_positive)

        @validate_call
        def process(data: Scores): ...
    """
    return Annotated[dict, for_each_value(build_typing_rule(value_rule))]
