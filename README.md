# Лабораторная работа № 8. Непрерывная интеграция

Функция `app.discount.final_price(amount)` принимает целое число рублей.
При сумме от 5000 действует скидка 5 % с округлением цены вниз; нулевая или
отрицательная сумма вызывает `ValueError`.

## Локальная проверка

Из корня проекта (Python 3.12):

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ruff check .
pytest
pip-audit -r requirements.txt
```

## GitHub Actions

При push в `main` и на pull request запускаются три независимые проверки:
`lint`, `tests` и `audit`. После первого запуска в Settings → Rules → Rulesets
для default branch нужно включить активное правило: изменения только через PR
(0 обязательных одобрений), обязательные проверки `lint`, `tests`, `audit`.
Сам файл workflow **не** запрещает слияние: это обеспечивает правило в GitHub.

Для проверки правила в первой отдельной ветке добавьте неиспользуемый
`import os` в начало `app/discount.py`, затем удалите его в той же ветке
после отказа lint. Во второй ветке измените условие `amount >= 5000` на
`amount >= 6000`, проверьте отказ tests и закройте PR без слияния.
