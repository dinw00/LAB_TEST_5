
## Стек

* Python 3.11+
* Selenium WebDriver 4.x
* unittest (стандартная библиотека)
* Google Chrome + ChromeDriver (автоматически подхватывается Selenium Manager)

## Структура

```
LAB_WEB/
├── pages/                  # Page Object-классы
│   ├── base_page.py        # общие действия (fill / click / scroll / screenshot)
│   ├── login_page.py       # страница авторизации
│   ├── inventory_page.py   # каталог товаров
│   └── cart_page.py        # корзина и шаги оформления заказа
├── tests/
│   └── test_smoke.py       # 11 дымовых тест-кейсов
├── screenshots/            # создаётся автоматически
├── run_smoke.py            # запускалка
├── requirements.txt
└── README.md
```

## Установка

```bash
cd LAB_WEB
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Chrome должен быть установлен в системе. ChromeDriver подбирается
автоматически средствами Selenium Manager (встроен в selenium 4.x).

## Запуск

```bash
python run_smoke.py
```

По умолчанию браузер запускается в **headless-режиме**.
Чтобы наблюдать за выполнением визуально:

```bash
set HEADLESS=0
python run_smoke.py
```

После прогона:
* в консоли — отчёт unittest со списком пройденных / упавших кейсов;
* в каталоге `screenshots/` — PNG-снимки ключевых шагов
  (имя вида `YYYYMMDD_HHMMSS_<тег>.png`).

## Чек-лист тестов

| ID         | Процесс            | Сценарий                                                   | Проверка                                               |
|------------|--------------------|------------------------------------------------------------|--------------------------------------------------------|
| TC-WEB-01  | Авторизация        | Открыть страницу логина                                    | Отображается логотип `.login_logo`                     |
| TC-WEB-02  | Авторизация        | Войти с неверными учётными данными                         | Выводится сообщение об ошибке                          |
| TC-WEB-03  | Авторизация        | Вход под `locked_out_user`                                 | Сообщение «locked out»                                 |
| TC-WEB-04  | Авторизация        | Успешный вход `standard_user / secret_sauce`               | Заголовок страницы = «Products»                        |
| TC-WEB-05  | Каталог            | Открыть каталог после входа                                | На странице 6 карточек товаров                         |
| TC-WEB-06  | Каталог / скролл   | Скролл страницы к футеру `.footer`                         | Футер становится видимым                               |
| TC-WEB-07  | Каталог            | Сортировка «Price (low to high)»                           | Первая цена = `$7.99`                                  |
| TC-WEB-08  | Корзина            | Добавить «Sauce Labs Backpack»                             | Счётчик корзины = 1                                    |
| TC-WEB-09  | Корзина            | Удалить «Sauce Labs Backpack» из каталога                  | Счётчик корзины = 0                                    |
| TC-WEB-10  | Оформление заказа  | Добавить товар → Cart → Checkout → Info → Overview → Finish| Появляется «Thank you for your order!»                 |
| TC-WEB-11  | Выход              | Burger → Logout                                            | Возврат на страницу логина (виден `.login_logo`)       |

Таким образом покрыты все обязательные действия лабораторной работы:

* **Заполнение полей ввода** — логин/пароль (TC-02..04), форма Checkout (TC-10);
* **Нажатие кнопок** — Login, Add / Remove, Checkout, Continue, Finish, Logout;
* **Скриншоты** — сохраняются на ключевых шагах каждого кейса;
* **Скролл по локатору** — TC-WEB-06 (к `.footer`) и TC-WEB-10 (к кнопке Finish).

## Тестовые данные

| Роль                | Логин              | Пароль         |
|---------------------|--------------------|----------------|
| Обычный пользователь| `standard_user`    | `secret_sauce` |
| Заблокированный     | `locked_out_user`  | `secret_sauce` |
| Неверные данные     | `wrong_user`       | `wrong_password` |
