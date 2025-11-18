from .base_page import BasePage
from selenium.webdriver.common.by import By

class QAJobsPage(BasePage):
    """QA pozisyonlarinin listelendigi sayfada ilanlari goruntuleme ve secim islemlerini yonetir"""

    # QA iş ilanı kartlarını temsil eden locator
    QA_JOB_LIST = (By.CSS_SELECTOR, "a[class*='posting-card']")

    # İlk QA ilanına tıklayan fonksiyondur
    def click_first_qa_job(self):
        job_list = self.wait_for_element(self.QA_JOB_LIST)  # QA ilanlarını görünene kadar bekler
        job_list.click()  # İlk QA ilanına tıklar

    # QA iş ilanlarının sayısını dönen fonksiyon
    def get_qa_job_count(self):
        return len(self.driver.find_elements(*self.QA_JOB_LIST))  # Listedeki QA ilanı sayısını döner