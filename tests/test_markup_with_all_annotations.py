from selene import browser, have
import allure


@allure.title('Проверяем название Issue и делаем разметку тестов всеми аннотациями')
@allure.epic('Веб-интерфейс GitHub')
@allure.feature('Управление вопросами')
@allure.story('Поиск и проверка Issue через поиск пользователя')
@allure.tag('issue', 'search')
@allure.severity(allure.severity_level.CRITICAL)
@allure.label('owner', 'Boddxi')
@allure.description('Этот тест проверяет полный сценарий поиска Issue через поиск пользователя на GitHub')
@allure.link('https://github.com/Boddxi/practice_autotests', name='Target Repository')
def test_markup_with_all_annotations(windows_size):
    open_github()
    open_the_search_bar()
    search_for_a_specific_user('Boddxi')
    go_to_the_users_section()
    open_the_found_profile('Boddxi')
    go_to_the_repository('practice_autotests')
    go_to_issues()
    check_the_text_in_the_issue_header('new issue for homework_10')


@allure.step('Открываем Github')
def open_github():
    browser.open("https://github.com")


@allure.step('Открываем строку поиска')
def open_the_search_bar():
    browser.element(".header-search-button").click()


@allure.step('Ищем репозиторий {repo}')
def search_for_a_specific_user(repo):
    browser.element('#query-builder-test').type(repo).press_enter()


@allure.step('Переходим в раздел Users')
def go_to_the_users_section():
    browser.element('[id = ":R6f6qmdb:--label"]').click()


@allure.step('Открываем профиль {user}')
def open_the_found_profile(user):
    browser.element(f'[href="/{user}"]').click()


@allure.step('Переходим в репозиторий {value}')
def go_to_the_repository(value):
    browser.element(f'[href="/Boddxi/{value}"]').click()


@allure.step('Переходим в issues')
def go_to_issues():
    browser.element('//span[text()="Issues"]').click()


@allure.step('Проверяем наличие Issue с названием {title}')
def check_the_text_in_the_issue_header(title):
    browser.element("[data-testid='issue-pr-title-link']").should(have.text(title))
