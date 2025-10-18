from selenium.webdriver.common.by import By
import conftest
from pages.base_page import BasePage

class InformacoesPage(BasePage):

    def __init__(self):
        self.driver = conftest.driver
        self.first_name_field = (By.ID, 'first-name')
        self.lastName_field = (By.ID, 'last-name')
        self.postal_code_field = (By.ID, 'postal-code')
        self.confirmar_button = (By.XPATH,  '//*[contains(@class, "btn_primary cart_button")]')
        self.titlePage = (By.XPATH, '//*[contains(@class, "subheader")]')



    # Checkout: Your Information
    def preencher_informacoes_pessoais(self, firstName, lastName, postalCode):
        self.escrever(self.first_name_field, firstName)
        self.escrever(self.lastName_field, lastName)
        self.escrever(self.postal_code_field, postalCode)
        self.clicar(self.confirmar_button)

    def verificar_dados_sucesso(self):
        self.verificar_se_elemento_existe(self.titlePage)
