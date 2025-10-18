# login_page.py
from time import sleep

import pytest
import conftest
from pages.car_page import CarPage
from pages.home_page import HomePage
from pages.informacoes_page import InformacoesPage
from pages.login_page import LoginPage

@pytest.mark.usefixtures("setup_teardown")

class TestCT03:
    def test_ct03_informacoes_valida(self):

        driver = conftest.driver
        login_page = LoginPage()
        home_page = HomePage()
        car_page = CarPage()
        informacoes_page = InformacoesPage()

        login_page.fazer_login('standard_user', 'secret_sauce')
        home_page.adicionar_novo_produto(1)
        home_page.acessarCarrinhoComprar()
        sleep(3)
        car_page.verificar_nome_produto(1, 'Sauce Labs Backpack')
        car_page.checkoutProduto()
        sleep(3)
        informacoes_page.preencher_informacoes_pessoais('Caique','Moreira','312312312')
        sleep(3)
        informacoes_page.verificar_dados_sucesso()
        sleep(3)
