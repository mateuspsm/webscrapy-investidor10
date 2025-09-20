from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time
import pyautogui as py
import re

# Planilha da B3
nome_do_arquivo = 'movimentacao-completa.xlsx'

# Url do site
url_do_investidor10 = "https://investidor10.com.br/wallet/my-wallet/entries"

# Leitura da planilha
df = pd.read_excel(nome_do_arquivo)

# Iniciando o Selenium para intereção e abrir navegador
driver = webdriver.Chrome()

# Resolução que a tela do chrome irá abrir
driver.set_window_size(945,1020)
driver.get(url_do_investidor10)

# Tempo de espera para pagina carregar, pode ser mais dependendo da sua internet
time.sleep(7)

# Dados de Login
login = "email@gmail.com"
password = "suasenha"

# Fechar pup em cima dos campos de login
py.moveTo(770,429,duration=3)
py.click()

# Digita o Login
py.moveTo(618,558,duration=3)
py.click()
py.hotkey('ctrl','a')
py.write(login)

# Digita a Senha
py.moveTo(624,624,duration=3)
py.click()
py.hotkey('ctrl','a')
py.write(password)
py.hotkey('enter')

"""
Opcional, só se aparecer pup-up para baixar o app de celular

py.moveTo(909,604,duration=3)
py.click()
"""