from selenium.webdriver.common.by import By

class CheckoutOverviewPage:
    def __init__(self, driver):
        self.driver = driver
        self.finish_button = (By.ID, "finish")
        self.complete_header = (By.CLASS_NAME, "complete-header")

    def click_finish(self):
        self.driver.find_element(*self.finish_button).click()
        
    def get_confirmation_message(self):
        return self.driver.find_element(*self.complete_header).text