# Stellar Burgers — UI-автотесты

Selenium + pytest + Allure. Page Object: страницы в `pages/`, локаторы в `locators/`. Пользователь для сценариев создаётся через API (`methods/auth_api.py`), после теста удаляется.


## Установка

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Сырые данные для Allure пишутся в `allure-results` (папка очищается перед прогоном, см. `pytest.ini`).

## Запуск

```bash
python -m pytest
```

## Allure

```bash
allure serve allure-results
```


## Структура

| Путь | Назначение |
|------|------------|
| `tests/` | Тесты по модулям: конструктор, лента, ЛК, восстановление пароля |
| `pages/` | Page Object по экранам |
| `locators/locators.py` | Локаторы |
| `methods/auth_api.py` | Класс `AuthApi`: регистрация / удаление пользователя |
| `data.py` | URL приложения, API, пароль тестового пользователя |

Базовый URL приложения: `data.py` → `BASE_URL`.
