from selenium.webdriver.common.by import By # O 'By' PRECISA SER IMPORTADO AQUI

class ProductsPage:
    def __init__(self, driver):
        self.driver = driver
        # ... (URL)
        # BOTAO MOCHILA
        self.add_to_cart_sauce_labs_backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
        # BOTAO JAQUETA
        self.add_to_cart_sauce_labs_fleece_jacket = (By.ID, "add-to-cart-sauce-labs-fleece-jacket")
        self.shopping_cart_link = (By.CLASS_NAME, "shopping_cart_link")
        
        # PREÇO MOCHILA
        self.backpack_price_element = (By.CSS_SELECTOR, ".inventory_item:nth-child(1) .inventory_item_price") 
        # PREÇO JAQUETA
        self.jacket_price_element = (By.CSS_SELECTOR, ".inventory_item:nth-child(4) .inventory_item_price")
        
    def go_to_page(self):
        self.driver.get(self.url)

    def add_item_to_cart(self, item_name):
        if item_name == "backpack":
            self.driver.find_element(*self.add_to_cart_sauce_labs_backpack).click()
        elif item_name == "jacket":
            self.driver.find_element(*self.add_to_cart_sauce_labs_fleece_jacket).click()
            
    def get_price(self, item_name):
        if item_name == "backpack":
            price_element = self.driver.find_element(*self.backpack_price_element).text
            return float(price_element.replace('$', ''))
        # [ADICIONE ESTA NOVA LÓGICA]
        elif item_name == "jacket":
            price_element = self.driver.find_element(*self.jacket_price_element).text
            return float(price_element.replace('$', ''))
        return 0

    def go_to_cart(self):
        self.driver.find_element(*self.shopping_cart_link).click()