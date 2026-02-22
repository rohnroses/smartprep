# SmartPrep Backend

## Как запустить:
1. Клонировать репозиторий.
2. Создать виртуальное окружение: `python -m venv venv`.
3. Активировать его: 
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. Установить зависимости: `pip install -r requirements.txt`.
5. Накатить миграции: `python manage.py migrate`.
6. Загрузить тестовые вопросы: `python manage.py loaddata testing_data.json`.
7. Запустить сервер: `python manage.py runserver`.

**Документация API:** http://127.0.0.1:8000/api/docs/