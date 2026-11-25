# КТ 8

Создание окружения и установка библиотек:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Запуск тестов и создание отчетов:

```powershell
pytest --cov=app --cov-report=term --alluredir=allure-results
allure serve allure-results
```
