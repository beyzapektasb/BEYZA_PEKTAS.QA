import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

@pytest.fixture
def driver():
    """Chrome tarayiciyi baslatir ve test sonunda kapatir"""
    # Manuel 64-bit driver yolu
    service = Service("drivers/chromedriver.exe")
    
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()