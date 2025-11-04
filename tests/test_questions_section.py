import pytest
from data import Data
from pages.main_page import MainPage

@pytest.mark.parametrize("question_text, expected_answer", [(item["question"], item["answer"]) for item in Data.FAQ_DATA],
                         ids=[item["question"] for item in Data.FAQ_DATA])
def test_faq_answer(driver, question_text, expected_answer):
    main_page = MainPage(driver)
    main_page.open(Data.SAMOKAT)
    main_page.close_cookie_banner()

    main_page.click_question(question_text)

    actual_answer = main_page.get_answer_text(question_text)
    assert expected_answer == actual_answer, f"Ответ для '{question_text}' некорректный"
