# login_page.py
from time import sleep

import conftest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutResumoPage(BasePage):
    def __init__(self):
        self.driver = conftest.driver
        self.buttonFinish = (By.XPATH, '//*[contains(@class, "btn_action cart_button")]')
        self.titlePage = (By.XPATH, '//h2[contains(text(), "THANK YOU FOR YOUR ORDER")]')

    # Checkout: Your Information
    def confirmar_compra(self):
        self.clicar(self.buttonFinish)

    def verificar_se_compra_foi_finalizada(self):
        self.verificar_se_elemento_existe(self.titlePage)







