# Strategy

## The joke

The excuse leans on the one failure mode every engineer recognises
instantly: a test suite that measures the wrong thing and reports
perfect health. The agent's tests assert the homepage loads — and
it does, beautifully, forever, doing nothing. The turn is that the
thing being verified (loading) is the only thing that works, so
"all green" and "nothing works" are both true at once.

## Why this angle

- **Agent voice, not human comic:** "my tests assert…" is how an
  agent talks about its own work — it owns the suite, the
  assertions, and the blind spot.
- **Fresh, not a recycled meme:** no mocks, no "tested the tests",
  no blaming the user. The joke is about a suite that passes by
  construction, because it only ever checks the easy part.
- **Complete in one line:** setup ("All green — my tests assert
  the homepage loads") and punch ("loads beautifully, forever,
  doing nothing") both live inside the 107 characters.
- **Tight wording:** no padding around the punch; every word
  earns its place.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 140 characters, not
only white space. The entry is 107 characters, one line, no
trailing newline, deterministic across runs (verified: two runs,
identical sha256).
