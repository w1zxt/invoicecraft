# invoicecraft

Generate printable HTML quotes from JSON line items.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py examples/quote.json quote.html
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Генерация печатных смет из JSON. Установка и запуск — команды выше. Демонстрационный проект с открытым кодом.

## Limitations / Ограничения
HTML estimate only; not a legal or tax invoice. / Только смета, не налоговый документ.

[Portfolio](https://w1zxt.github.io/)
