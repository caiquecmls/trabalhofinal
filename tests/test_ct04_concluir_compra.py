# login_page.py
from time import sleep
import pytest
import conftest
from pages.car_page import CarPage
from pages.checkout_resumo_page import CheckoutResumoPage
from pages.home_page import HomePage
from pages.informacoes_page import InformacoesPage
from pages.login_page import LoginPage

@pytest.mark.usefixtures("setup_teardown")

class TestCT04:
    def test_ct04_concluir_compra(self):

        driver = conftest.driver
        login_page = LoginPage()
        home_page = HomePage()
        car_page = CarPage()
        informacoes_page = InformacoesPage()
        checkout_resumo_page = CheckoutResumoPage()

        login_page.fazer_login('standard_user', 'secret_sauce')
        home_page.adicionar_novo_produto(1)
        sleep(3)
        home_page.acessarCarrinhoComprar()
        car_page.verificar_nome_produto(1, 'Sauce Labs Backpack')
        car_page.checkoutProduto()
        sleep(3)
        informacoes_page.preencher_informacoes_pessoais('Caique','Moreira','312312312')
        sleep(3)
        informacoes_page.verificar_dados_sucesso()
        sleep(3)
        checkout_resumo_page.confirmar_compra()
        checkout_resumo_page.verificar_se_compra_foi_finalizada()
        sleep(3)