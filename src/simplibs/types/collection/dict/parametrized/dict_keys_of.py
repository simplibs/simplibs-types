from typing import Any
from typing import Annotated
from simplibs.rules import build_typing_rule
from simplibs.rules import for_each_key


def dict_keys_of(key_rule: Any) -> Any:
    """Validated type for a dictionary whose every key satisfies a given rule.

    Init Params:
        key_rule (Rule | type | Annotated): Rule, plain type or validated
            type that every single key of the dictionary must satisfy.

    Validation pipeline:
        1. Value must be of type `dict`.
        2. Every key of the dictionary must satisfy `key_rule`.

    Detailed description:
        `key_rule` is applied to each key individually (see `for_each_key`) —
        if validation fails for a single key, validation of the whole
        dictionary fails. It may be a Rule, a plain type such as `str`, or
        another validated type such as `str_slug`; the latter two are turned
        into a rule with `build_typing_rule`. A bare callable (e.g. a lambda)
        is rejected with a `ParamError` — wrap it in `user_rule` first.
        The other side of the pairs (the values) is not checked.

    Example:
        Slugs = dict_keys_of(str_slug)

        @validate_call
        def process(data: Slugs): ...
    """
    return Annotated[dict, for_each_key(build_typing_rule(key_rule))]
