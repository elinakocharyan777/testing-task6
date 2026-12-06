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

Код выхода: 0

## 2. Flake8

~~~~bash
flake8 --extend-ignore=CCR001 src 
~~~~

~~~~text

~~~~

Код выхода: 0

## 3. Когнитивная сложность

~~~~bash
flake8 --select=CCR001 --max-cognitive-complexity=7 src 
~~~~

~~~~text

~~~~

Код выхода: 0

## 4. Pyrefly

~~~~bash
pyrefly check --config pyrefly.toml 
~~~~

~~~~text
 INFO Checking project configured at `./pyrefly.toml`
 INFO 0 errors

~~~~

Код выхода: 0

## 5. Vulture

~~~~bash
vulture src vulture_whitelist.py 
~~~~

~~~~text

~~~~

Код выхода: 0

## 6. Bandit

~~~~bash
bandit -r src 
~~~~

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-05 19:16:58.205706+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 658
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

~~~~

Код выхода: 0

## 7. pytest

~~~~bash
python -m pytest -q 
~~~~

~~~~text
.......................................................................  [100%]
71 passed in 5.95s

~~~~

Код выхода: 0

