import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

from pages.home_page import HomePage
from pages.qa_jobs_page import QAJobsPage
from pages.job_detail_page import JobDetailPage

@pytest.fixture
def driver():
    """Chrome tarayiciyi baslatir ve test sonunda kapatir"""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_insider_qa_job_flow(driver):
    """Insider QA is ilani akiş testini calistirir"""
    
    # Ana sayfayı aç
    home_page = HomePage(driver)
    home_page.open_page("https://useinsider.com/")
    assert home_page.is_home_page_open(), "Ana sayfa acilamadi"  # Ana sayfa kontrolü

    # Company > Careers sayfasını aç
    home_page.open_careers_page()
    assert home_page.check_careers_blocks(), "Careers sayfasidaki bloklar gorunmuyor"  # Careers blokları kontrolü

    # QA Jobs sayfasını aç ve filtre uygula
    qa_page = QAJobsPage(driver)
    qa_page.open_page("https://useinsider.com/careers/quality-assurance/")
    qa_page.click_button("See all QA jobs")  # See all QA jobs butonuna tıkla
    qa_page.apply_filters(location="Istanbul, Turkey", department="Quality Assurance")  # Filtreleri uygula

    # QA job listesi kontrolü
    job_count = qa_page.get_qa_job_count()
    assert job_count > 0, "QA is ilani listesi boş!"  # Listede en az bir ilan olmalı

    # İlk QA ilanını aç
    qa_page.click_first_qa_job()

    # Job detay sayfasını kontrol et
    job_detail = JobDetailPage(driver)
    assert job_detail.is_lever_page(), "Lever basvuru formuna yonlendirme basarisiz!"  # Lever sayfası kontrolü