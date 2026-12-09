from hypothesis import given, strategies as st
from boltons.strutils import camel2under, under2camel

word = st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=1, max_size=8)
snake_name = st.lists(word, min_size=1, max_size=4).map("_".join)


@given(snake_name)
def test_under2camel_round_trip(s):
    assert camel2under(under2camel(s)) == s
