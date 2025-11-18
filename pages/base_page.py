from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

class BasePage:
    """Tüm sayfalarda ortak kullanilacak metodlar ve POM yapisinin temel class'i"""

    def _init_(self, driver, timeout=15):
        self.driver = driver  # Selenium WebDriver nesnesi
        self.timeout = timeout  # Explicit wait için süre
        self.wait = WebDriverWait(driver, timeout)  # Explicit wait objesi

    def go(self, url):
        """Belirtilen URL'i açar"""
        self.driver.get(url)

    def find(self, by_locator):
        """Tek bir elementi bulur"""
        return self.wait.until(EC.presence_of_element_located(by_locator))

    def finds(self, by_locator):
        """Birden fazla elementi bulur"""
        return self.wait.until(EC.presence_of_all_elements_located(by_locator))

    def click(self, by_locator):
        """Elemente tiklar"""
        element = self.wait.until(EC.element_to_be_clickable(by_locator))
        element.click()
        return element

    def send_keys(self, by_locator, text):
        """Elemente yazi gönderir"""
        element = self.find(by_locator)
        element.clear()  # Önce eski metni temizler
        element.send_keys(text)

    def get_text(self, by_locator):
        """Elementten text alir"""
        return self.find(by_locator).text

    def is_displayed(self, by_locator):
        """Element görünür mü kontrol eder, timeout olursa False döner"""
        try:
            return self.find(by_locator).is_displayed()
        except TimeoutException:
            return False

    def wait_for_visibility(self, by_locator):
        """Element görünür olana kadar bekler"""
        return self.wait.until(EC.visibility_of_element_located(by_locator))

    def wait_for_clickable(self, by_locator):
        """Element tiklanabilir olana kadar bekler"""
        return self.wait.until(EC.element_to_be_clickable(by_locator))