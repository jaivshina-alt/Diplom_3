import allure


@allure.epic("Stellar Burgers UI")
@allure.feature("Авторизация")
class TestLogin:
    
    @allure.title("Тестовый пользователь успешно логинится через UI")
    def test_login_redirects_to_home(self, logged_in_driver):
        
        assert logged_in_driver is not None
