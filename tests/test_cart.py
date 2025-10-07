import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By 

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage 
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage # NOVO IMPORT

@pytest.fixture
def driver():
    # Inicialização do driver com Implicit Wait de 10 segundos
    driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    driver.implicitly_wait(10) # Tempo de espera para todos os elementos
    yield driver
    driver.quit()

def test_add_two_items_and_complete_checkout(driver):
    # 1. FAZER O LOGIN
    login_page = LoginPage(driver)
    login_page.go_to_page()
    login_page.login("standard_user", "secret_sauce") 
    
    products_page = ProductsPage(driver)
    
    # 2. ADICIONAR OS DOIS ITENS
    products_page.add_item_to_cart("backpack")
    products_page.add_item_to_cart("jacket")
    
    # 3. IR PARA O CARRINHO
    products_page.go_to_cart()
    
    # 4. CLICAR NO CHECKOUT
    driver.find_element(By.ID, "checkout").click() 

    # 5. PREENCHER INFORMAÇÕES DO CHECKOUT
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_user_info("Alex", "Zika", "01234") 
    checkout_page.click_continue()
    
    # ASSERT DE FLUXO (Se está na página de Overview)
    assert "checkout-step-two" in driver.current_url

    # 6. FINALIZAR A COMPRA
    overview_page = CheckoutOverviewPage(driver)
    overview_page.click_finish()
    
    # ASSERT FINAL: VERIFICAR A MENSAGEM DE SUCESSO
    confirmation_message = overview_page.get_confirmation_message()
    assert confirmation_message == "Thank you for your order!"