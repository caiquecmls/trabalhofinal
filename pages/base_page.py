from selenium.webdriver import Keys

import conftest

class BasePage:
    def __init__(self):
        self.driver = conftest.driver

    def localizar_elemento(self, locator):
        return self.driver.find_element(*locator)

    def localizar_elementos(self, locator):
        return self.driver.find_elements(*locator)

    def escrever(self, locator, entrada):
        return self.localizar_elemento(locator).send_keys(entrada)

    def clicar(self, locator):
        return self.localizar_elemento(locator).click()

    def verificar_se_elemento_existe(self, locator):
        assert self.localizar_elemento(locator).is_displayed(), f"elemento {locator} nao encontrado"