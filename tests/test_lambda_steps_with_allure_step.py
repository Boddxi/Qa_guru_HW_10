import allure
from selene import browser, have
from selenium.webdriver.chrome.options import Options


@allure.title('Проверяем название Issue используя лямбда шаги через with allure.step')
def test_lambda_steps_with_allure_step(windows_size):
    options = Options()
    browser.config.driver_options = options

    with allure.step('Открываем Github'):
        browser.open("https://github.com")

    with allure.step('Открываем строку поиска'):
        browser.element(".header-search-button").click()

    with allure.step('Находим пользователя Boddxi'):
        browser.element('#query-builder-test').type('Boddxi').press_enter()

    with allure.step('Переходим в раздел Users'):
        browser.element("[id = ':R6f6qmdb:--label']").click()

    with allure.step('Открываем профиль Boddxi'):
        browser.element('[href="/Boddxi"]').click()

    with allure.step('Переходим в репозиторий "practice_autotests"'):
        browser.element('[href="/Boddxi/practice_autotests"]').click()

    with allure.step('Переходим в issues'):
        browser.element("//span[text()='Issues']").click()

    with allure.step('Проверяем текст в заголовке issue'):
        browser.element("[data-testid='issue-pr-title-link']").should(have.text('new issue for homework_10'))
