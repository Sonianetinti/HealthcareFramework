from selenium import webdriver
from config.settings import Config

def get_driver():

    if Config.BROWSER == "chrome":
        driver = webdriver.Chrome()

    elif Config.BROWSER == "firefox":
        driver = webdriver.Firefox()

    else:
        raise Exception("Browser not supported")

    driver.maximize_window()
    return driver