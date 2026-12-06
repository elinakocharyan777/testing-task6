#!/usr/bin/env bash
set -euo pipefail

report=${REPORT_PATH:-static-analysis-report.md}
printf '# Статический анализ и тесты\n\n' > "$report"

run_check() {
    local title=$1
    shift
    local status=0

    {
        printf '## %s\n\n' "$title"
        printf '~~~~bash\n'
        printf '%q ' "$@"
        printf '\n~~~~\n\n~~~~text\n'
    } >> "$report"

    "$@" 2>&1 | tee -a "$report" || status=$?

    printf '\n~~~~\n\nКод выхода: %d\n\n' "$status" >> "$report"
    return "$status"
}

check_black() {
    printf '%s\n' '$ find src tests vulture_whitelist.py -type f -name "*.py" -print0 | xargs -0 -n 1 black --check --diff'
    find src tests vulture_whitelist.py -type f -name '*.py' -print0 \
        | xargs -0 -n 1 black --check --diff
}

run_check '1. Black' check_black
run_check '2. Flake8' flake8 --extend-ignore=CCR001 src
run_check '3. Когнитивная сложность' flake8 --select=CCR001 --max-cognitive-complexity=7 src
run_check '4. Pyrefly' pyrefly check --config pyrefly.toml
run_check '5. Vulture' vulture src vulture_whitelist.py
run_check '6. Bandit' bandit -r src
run_check '7. pytest' python -m pytest -q
