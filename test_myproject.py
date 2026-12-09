# from hypothesis import example, given, strategies as st
# from boltons.strutils import camel2under

#  Strategy: what inputs Hypothesis should generate.
#  camel2under accepts any string, so we use st.text().
# any_string = st.text()

#  @given(any_string)
#  def test_camel2under_output_has_no_uppercase(s):
#      result = camel2under(s)
#      assert not any(c.isupper() for c in result)

# @given(any_string)
# @example('ℂ')
# def test_camel2under_output_has_no_uppercase(s):
#     result = camel2under(s)
#     assert not any(c.isupper() for c in result)
from hypothesis import given, strategies as st
from boltons.strutils import camel2under, under2camel

word = st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=1, max_size=8)
snake_name = st.lists(word, min_size=1, max_size=4).map("_".join)


@given(snake_name)
def test_under2camel_round_trip(s):
    assert camel2under(under2camel(s)) == s