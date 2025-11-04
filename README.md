# Sprint_6

# Тестирование сайта "Самокат"

Автоматизация тестирования главной страницы сайта [Самокат](https://qa-scooter.praktikum-services.ru/) с помощью Selenium, Pytest и Allure.

project/
│
├─ locators/   
│   ├─ main_page_locators.py
│   └─ order_page_locators.py
│
├─ pages/ 
│   ├─ base_page.py
│   ├─ main_page.py
│   └─ order_page.py
│
├─ tests/ 
│   ├─ test_logo.py
│   ├─ test_order_positive_flow.py
│   └─ test_questions_section.py
│
├─ .gitignore 
├─ conftest.py
├─ data.py 
├─ README.md
└─ requirements.txt 

# Используемые технологии

Python 3.14+

Selenium

Pytest

Allure

WebDriver (Chrome/Firefox)

# Особенности

Используется Page Object Model.

FAQ тесты проверяют раскрытие ответа на каждый вопрос.

Логотипы Самоката и Яндекса проверяются отдельно, с открытием новой вкладки для Яндекса.

Поддержка отчётов Allure для визуализации результатов тестирования.