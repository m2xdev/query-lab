# query-lab

Учебный полигон для демонстрации SQL-инъекций и защиты от них через
[query-sql](https://github.com/m2xdev/query-sql) (`query_shield.py`).

## Что это

Flask-приложение с парами маршрутов: уязвимая версия и защищённая версия
рядом, чтобы наглядно показать, как параметризация и валидация из
`query_shield` блокируют реальные SQL-инъекции.

| Маршрут | Что показывает |
|---|---|
| `/vuln/login` | Обход авторизации через конкатенацию (`' OR '1'='1`) |
| `/secure/login` | Тот же логин, но через `safe_query()` — параметризация |
| `/vuln/search` | Поиск товаров с конкатенацией в SQL |
| `/secure/search` | Поиск через `safe_query()` |
| `/vuln/table` | Имя таблицы подставляется в запрос напрямую |
| `/secure/table` | Имя таблицы проходит `validate_identifier()` |

## Установка и запуск

```bash
git clone https://github.com/m2xdev/query-lab
cd query-lab
pip install -r requirements.txt
python query_lab.py
```

Открыть в браузере: `http://127.0.0.1:5000`

Тестовые SQL-payload'ы — прямо на страницах уязвимых маршрутов.

При первом запуске автоматически создаётся `query_lab.db` с тестовыми
пользователями и товарами.

> 💡 Если после тестирования `DROP TABLE` что-то перестало работать —
> удали файл `query_lab.db` и перезапусти `python query_lab.py`,
> база пересоздастся автоматически.

## ⚠️ Дисклеймер / Disclaimer

### Русская версия

Этот репозиторий содержит **намеренно уязвимый код** (маршруты `/vuln/*`)
и предназначен исключительно для обучения и демонстрации механизмов
SQL-инъекций и защиты от них.

- Запускайте только локально или в изолированной среде (Docker/VM), никогда —
  на публичном сервере или в общей сети.
- Не используйте код из `/vuln/*` маршрутов как образец для реальных
  проектов — это намеренные антипримеры.
- Не тестируйте техники, показанные здесь, на чужих сайтах, системах или
  базах данных без явного разрешения — это может быть незаконно и
  преследоваться по закону.
- Тестовые учётные данные (пароли пользователей в базе) захардкожены и не
  хешированы — это сделано специально для наглядности демонстрации,
  никогда не делайте так в реальных проектах.

Программное обеспечение предоставляется **«КАК ЕСТЬ»**, без каких-либо
явных или подразумеваемых гарантий.

Автор (m2xdev) **не несёт ответственности** за:
- любой прямой, косвенный, случайный или иной ущерб, возникший в результате
  использования, изменения, распространения или невозможности использования
  данного программного обеспечения;
- любые последствия использования кода в незаконных целях;
- потерю данных, простой систем или иные убытки, связанные с запуском
  данного кода в неподходящей среде (например, на публичном сервере).

Используя данный код, вы подтверждаете, что понимаете его учебный характер
и принимаете на себя всю ответственность за его дальнейшее использование.

### English version

This repository contains **intentionally vulnerable code** (`/vuln/*`
routes) and is intended solely for educational purposes — to demonstrate
SQL injection attack and defense mechanisms.

- Run locally or in an isolated environment (Docker/VM) only — never on a
  public server or shared network.
- Do not use the code in `/vuln/*` routes as a template for real projects —
  these are deliberate anti-patterns.
- Do not test the techniques shown here against third-party sites, systems,
  or databases without explicit authorization — doing so may be illegal and
  subject to prosecution.
- Test credentials (user passwords in the database) are hardcoded and not
  hashed — this is intentional for demonstration clarity; never do this in
  real projects.

The software is provided **"AS IS"**, without warranty of any kind, express
or implied.

The author (m2xdev) **shall not be liable** for:
- any direct, indirect, incidental, or other damages arising from the use,
  modification, distribution, or inability to use this software;
- any consequences of using the code for unlawful purposes;
- data loss, system downtime, or other losses related to running this code
  in an unsuitable environment (e.g., on a public server).

By using this code, you acknowledge its educational nature and accept full
responsibility for its subsequent use.

## Связанные проекты

- [query-sql](https://github.com/m2xdev/query-sql) — сама библиотека защиты
  (параметризация + валидация идентификаторов), которую тестирует эта лаба
- [xss-shield](https://github.com/m2xdev/xss-shield) — защита от XSS (nh3)
- [xss-lab](https://github.com/m2xdev/xss-lab) — учебный полигон для XSS