from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import shutil
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Caminho do perfil limpo que será criado para essa execução
PROFILE_PATH = r"C:\temp\selenium_clean_profile"

# Remove o diretório do perfil anterior, se existir, garantindo que nenhum dado salvo (como senhas) seja mantido
shutil.rmtree(PROFILE_PATH, ignore_errors=True)
os.makedirs(PROFILE_PATH, exist_ok=True)

# Configurações do navegador Chrome
options = Options()

# Cria um perfil de usuário isolado e novo
# Isso garante que o Chrome não carregue nenhuma senha ou histórico salvos que poderiam disparar o alerta de "senha vazada"
options.add_argument(f"--user-data-dir={PROFILE_PATH}")

# Impede que o Chrome exiba a tela de boas-vindas na primeira execução
options.add_argument("--no-first-run")

# Impede a verificação se o Chrome é o navegador padrão (reduz popups)
options.add_argument("--no-default-browser-check")

# Desativa o recurso de detecção de senhas vazadas (nem sempre suficiente sozinho, mas ajuda)
options.add_argument("--disable-features=PasswordLeakDetection")

# Desativa sincronização com conta Google, evitando que senhas sejam reimportadas
options.add_argument("--disable-sync")

# Abre o navegador no modo anônimo
# Ajuda a evitar popups de senha, notificações, cookies e extensões carregadas automaticamente
options.add_argument("--incognito")  # opcional, mas útil

# Desativa o gerenciador de senhas do Chrome
# Isso evita que o Chrome salve ou sugira senhas
prefs = {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
}
options.add_experimental_option("prefs", prefs)

# Inicializa o navegador com o ChromeDriver gerenciado automaticamente
browser = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

wait = WebDriverWait(browser, 15)
browser.maximize_window()

# faz o login e verifica se esta na pagina com o titulo Products
browser.get('https://www.saucedemo.com/v1/index.html')
userName = browser.find_element(By.ID, 'user-name')
userName.send_keys('standard_user')
password = browser.find_element(By.ID, 'password')
password .send_keys('secret_sauce')
sleep(2)
browser.find_element(By.ID, 'login-button').click()
titlePage = browser.find_element(By.XPATH, '//*[contains(@class, "product_label")]')
sleep(2)
assert titlePage.is_displayed()
assert titlePage.text == 'Products'
sleep(2)
# adiciona um produto da lista e verifica se esta dentro do carrinho de compras
buttonAddProductToCard = browser.find_element(By.XPATH, '(//button[contains(@class, "btn_primary") and contains(@class, "btn_inventory")])[1]')
buttonAddProductToCard.click()
sleep(2)
productCar = browser.find_element(By.ID, "shopping_cart_container")
productCar.click()
sleep(2)

#verificar se o produto adicionado esta correto
nameProduct1 = browser.find_element(By.XPATH, '(//div[contains(@class, "inventory_item_name")])[1]')
assert nameProduct1.text == 'Sauce Labs Backpack'

# volta para a vitrine de compra
buttonContinueShopping = browser.find_element(By.XPATH, '//a[contains(@class, "btn_secondary") and contains(@href, "./inventory.html")]')
buttonContinueShopping.click()
sleep(2)

# adiciona mais um produto ao carrinho

buttonAddProductToCard = browser.find_element(By.XPATH, '(//button[contains(@class, "btn_primary") and contains(@class, "btn_inventory")])[2]')
buttonAddProductToCard.click()
sleep(2)
productCar = browser.find_element(By.ID, "shopping_cart_container")
productCar.click()
sleep(2)

#verificar se o segundo produto adicionado esta correto
nameProduct2 = browser.find_element(By.XPATH, '(//div[contains(@class, "inventory_item_name")])[2]')
print(nameProduct2.text)
assert nameProduct2.text == 'Sauce Labs Bolt T-Shirt'

# prosseguir com a compra dos produtos
checkout = browser.find_element(By.XPATH, '//*[@class="btn_action checkout_button"]')
checkout.click()

# Checkout: Your Information

firstName = browser.find_element(By.ID, 'first-name')
firstName.send_keys('Caique')

lastName = browser.find_element(By.ID, 'last-name')
lastName.send_keys('Moreira')

postalCode = browser.find_element(By.ID, 'postal-code')
postalCode.send_keys('1231313123')
sleep(2)

buttonContinue = browser.find_element(By.XPATH,  '//*[contains(@class, "btn_primary cart_button")]')
buttonContinue.click()
sleep(2)

#validacao que foi para proxima pagina de detalhe de compra
titlePage2 = browser.find_element(By.XPATH, '//*[contains(@class, "subheader")]')
assert titlePage2.text == 'Checkout: Overview'
sleep(2)
#
buttonFinish = browser.find_element(By.XPATH, '//*[contains(@class, "btn_action cart_button")]')
buttonFinish.click()
sleep(2)

titlePage3 = browser.find_element(By.XPATH, '//h2[contains(text(), "THANK YOU FOR YOUR ORDER")]')
print(titlePage3.text)
assert titlePage3.text == 'THANK YOU FOR YOUR ORDER'


