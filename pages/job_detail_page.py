from .base_page import BasePage

class JobDetailPage(BasePage):
    """İs ilani detay sayfasini kontrol eder ve Lever basvuru sayfasina yonlendirmeyi dogrular"""

    # Lever başvuru sayfası açıldı mı kontrol eder
    def is_lever_page(self):
        return "lever.co" in self.driver.current_url