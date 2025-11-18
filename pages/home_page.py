from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    """Insider ana sayfasi ile ilgili islemleri yapar ve diger sayfalara yonlendirme saglar"""

    # Locators (sayfadaki elementler)
    LOGO = (By.CSS_SELECTOR, "img[alt='Insider Logo']")  # Ana sayfa logosu
    COMPANY_MENU = (By.XPATH, "//span[text()='Company']")  # Company menüsü
    CAREERS_BUTTON = (By.XPATH, "//a[text()='Careers']")  # Careers butonu

    # Ana sayfa açıldı mı kontrol eder
    def is_homepage_open(self):
        return self.is_displayed(self.LOGO)

    # Company → Careers yoluyla Careers sayfasına gider
    def go_to_careers_page(self):
        self.click(self.COMPANY_MENU)
        self.click(self.CAREERS_BUTTON)