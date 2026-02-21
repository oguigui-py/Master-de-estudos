from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Configurações
URL_PASTA = "COLE_A_URL_AQUI" # Certifique-se do https://

driver = webdriver.Safari()

# Define um tempo limite para carregar a página (30 segundos)
driver.set_page_load_timeout(30)

try:
    print("Abrindo o Safari e acessando o OneDrive...")
    driver.get(URL_PASTA)
    
    # Aguarda 5 segundos extras para garantir que o login/página carregue visualmente
    time.sleep(5)
    
    print("Página carregada com sucesso!")
    # ... resto do código de scroll e download ...

except Exception as e:
    print(f"Erro ao carregar a página: {e}")