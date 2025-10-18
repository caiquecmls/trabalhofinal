# login_page.py
from time import sleep

import pytest
import conftest
from pages.car_page import CarPage
from pages.home_page import HomePage
from pages.login_page import LoginPage

@pytest.mark.usefixtures("setup_teardown")

class TestCT02:
    def test_ct02_adicionar_produto(self):
        driver = conftest.driver
        login_page = LoginPage()
        home_page = HomePage()
        car_page = CarPage()

        login_page.fazer_login('standard_user', 'secret_sauce')
        home_page.adicionar_novo_produto(1)
        sleep(3)
        home_page.acessarCarrinhoComprar()
        car_page.verificar_nome_produto(1, 'Sauce Labs Backpack')
        sleep(3)
        car_page.checkoutProduto()
        sleep(3)