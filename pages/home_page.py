# login_page.py
from time import sleep

import conftest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self):
        self.driver = conftest.driver
        self.titulo_pagina = (By.XPATH, '//*[contains(@class, "product_label")]')
        self.carrinho = (By.ID, "shopping_cart_container")

    def verificar_login_sucesso(self):
        self.verificar_se_elemento_existe(self.titulo_pagina)

    def adicionar_novo_produto(self, indiceProduto):
        produto = f'(//button[contains(@class, "btn_primary") and contains(@class, "btn_inventory")])[{indiceProduto}]'
        self.clicar((By.XPATH, produto))

    def acessarCarrinhoComprar(self):
        self.clicar(self.carrinho)