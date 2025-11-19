from selene import browser, have
from selenium.webdriver.chrome.options import Options
import allure


@allure.title('Проверяем название Issue на чистом Selene (без шагов)')
def test_issue_title_verification(windows_size):
    options = Options()
    browser.config.driver_options = options
    # Открыть Github
    browser.open("https://github.com")

    # Открыть строку поиска
    browser.element(".header-search-button").click()

    # Найти пользователя Boddxi
    browser.element('#query-builder-test').type('Boddxi').press_enter()

    # Перейти в раздел Users
    browser.element("[id = ':R6f6qmdb:--label']").click()

    # Открыть профиль Boddxi
    browser.element('[href="/Boddxi"]').click()

    # Перейти в репозиторий "practice_autotests"
    browser.element('[href="/Boddxi/practice_autotests"]').click()

    # Перейти в issues
    browser.element("//span[text()='Issues']").click()

    # Проверить текст в заголовке issue
    browser.element("[data-testid='issue-pr-title-link']").should(have.text('new issue for homework_10'))
