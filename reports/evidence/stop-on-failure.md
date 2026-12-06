# Статический анализ и тесты

## 1. Black

~~~~bash
check_black 
~~~~

~~~~text
$ find src tests vulture_whitelist.py -type f -name "*.py" -print0 | xargs -0 -n 1 black --check --diff
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
--- src/formatting_example.py	2026-12-05 19:17:56.776806+00:00
+++ src/formatting_example.py	2026-12-05 19:17:57.876994+00:00
@@ -1 +1 @@
-sample  =  1
+sample = 1
would reformat src/formatting_example.py

Oh no! 💥 💔 💥
1 file would be reformatted.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.
All done! ✨ 🍰 ✨
1 file would be left unchanged.

~~~~

Код выхода: 1

