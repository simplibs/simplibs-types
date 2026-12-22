from typing import Any
from simplibs.types.primitive.str.direct.str_slug import str_slug
from simplibs.validate.testing import assert_type_contract


def test_str_slug_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_slug,
        valid_values=[
            "my-blog-post",
            "article-123",
            "simple",
        ],
        invalid_values=[
            "my-slug\n",  # Trailing newline
            "",
            "-my-blog-post",
            "my-blog-post-",
            "my--blog-post",
            "My-Blog-Post",
            "my_blog_post",
            "my blog post",
            "my-slug-٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
