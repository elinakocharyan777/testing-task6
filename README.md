# Домашнее задание 6. Статический анализ и CI

В GitHub Actions на ветке `main` прошли шесть проверок статического анализа. Pytest успешно выполнил 71 тест. Markdown-отчёт доступен в разделе **Artifacts**. [Успешный запуск](https://github.com/elinakocharyan777/testing-task6/actions/runs/47663291831)

Для проверок нужны Python 3.12 и Java в `PATH`. GitHub Actions устанавливает Temurin 25. Системные тесты запускают приложенный JAR на свободном локальном порту и завершают его после прогона.

Запуск из корня проекта на macOS или Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
java -version
bash scripts/check.sh
```

Команда сохраняет вывод в `static-analysis-report.md` и возвращает ненулевой код при сбое любой проверки.

- [Разбор правок](reports/analysis.md)
- [Фактический результат локального запуска](reports/evidence/local-run.md)
