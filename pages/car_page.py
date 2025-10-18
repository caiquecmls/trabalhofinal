from selenium.webdriver.common.by import By
import conftest
from pages.base_page import BasePage

class CarPage(BasePage):
    def __init__(self):
        self.driver = conftest.driver
        self.nome_Produto = '(//div[contains(@class, "inventory_item_name")])[{}]'
        self.button_Checkout = (By.XPATH, '//*[@class="btn_action checkout_button"]')

    def verificar_nome_produto(self, indice, nome_esperado):
        # Formata o XPath com o índice fornecido
        xpath_formatado = self.nome_Produto.format(indice)

        # Localiza o elemento usando o metodo herdado de BasePage
        nomeProduto = self.localizar_elemento((By.XPATH, xpath_formatado))

        # Verifica se o nome exibido no carrinho é igual ao nome esperado
        assert nomeProduto.text == nome_esperado, f"Produto esperado: '{nome_esperado}', mas encontrado: '{nomeProduto.text}'"

    def checkoutProduto(self):
        self.localizar_elemento(self.button_Checkout).click()
