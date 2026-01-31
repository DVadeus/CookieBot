import os
from selenium import webdriver
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
BROWSER = os.getenv("BROWSER")

def before_scenario(context, scenario):
    if not BASE_URL:
        raise Exception("BASE_URL environment variable is not set")
    
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    if BROWSER == "chrome":
        context.driver = webdriver.Chrome(options = options)
    else:
        raise Exception("Navegador no soportado: {BROWSER}")
    
    context.driver.get(BASE_URL)

def after_scenario(context, scenario):
    context.driver.quit()