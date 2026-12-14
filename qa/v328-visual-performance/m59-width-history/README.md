# V328 M59 width-only visual history

Separate pin 0df03858→eda6102c. Rebase only stored projected X in a later canonical same-facing, same-lane draw after a width change. Retains world movement, hit, pull, chain endpoint and reel behavior. Uses old/new unique anchor and byte-exact inverse; touched inline JS parsed.

24 modeled fixed-height 740↔800 sustained cases (both sides and three positions) corrected projected history, including nonzero render offset; transient return and unchanged viewport retained behavior. 48 additional boundary pairs tested; simultaneous lane changes stay stock and simultaneous turns keep old residual. Do not call this a general resize fix. Exact full private common HTML, natural match, native/browser resize and physical Android are not verified. No HTML/assets included.
