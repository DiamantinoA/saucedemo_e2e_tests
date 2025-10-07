from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        # Localizador do Total Final (Mantemos, mas não usaremos)
        self.total_final_label = (By.CLASS_NAME, "summary_total_label")
        # Localizador NOVO para o botão Checkout (O TIRA-TEIMA)
        self.checkout_button = (By.ID, "checkout") 

    def is_checkout_button_visible(self):
        # Tenta achar o botão com o Implicit Wait de 10s
        try:
            self.driver.find_element(*self.checkout_button)
            return True
        except:
            return False

    # Deixamos o get_total_final aqui, mas ele não será usado no teste
    def get_total_final(self):
        try:
            total_element = self.driver.find_element(*self.total_final_label)
            total_text = total_element.text
            dollar_index = total_text.index('$')
            price_string = total_text[dollar_index + 1:].strip()
            return float(price_string)
        except ValueError:
            return 0.0