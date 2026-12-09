# Property-based testing with Hypothesis: boltons `under2camel`

**Tested:** `under2camel` (boltons/strutils.py) with the round-trip property `camel2under(under2camel(s)) == s` for snake_case names.

**Found:** Hypothesis found and shrank a failure to `s='0_0'`: `'0_0'` → `'00'` → `'00'`. Digits can't be capitalized, so the word boundary is lost.

**Conclusion:** the code isn't wrong; the property was. The round trip only holds when each word starts with a letter and has 2+ characters.

![Test run](screenshot.png)