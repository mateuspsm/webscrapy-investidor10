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

### Movimentações com mouse na pagina
py.moveTo(924,249,duration=3)
py.click()
time.sleep(5)

# Regex para obeter o ticker do ativo
pattern = r"^\s*(\S+)"

# Interação linha a linha na planilha
for index,row in df.iterrows():

    # Resultado da busca pelo ticker do ativo
    match = re.search(pattern,row["Produto"])

    # Condição de compra e venda de ativo
    if row["Movimentação"] == "Transferência - Liquidação":
        if row["Entrada/Saída"] == "Credito":
            # Compra
            py.moveTo(388,292,duration=1)
            py.click()
        else:
            # Venda
            py.moveTo(637,287,duration=1)
            py.click()        
        
        if match.group().endswith("11"):
            #print("Fundo Imobiliario")
            # Fundo Imobiliario
            py.moveTo(384,387,duration=1)
            py.click()
            py.moveTo(355,496,duration=1)
            py.click()

        # Ticker
        py.moveTo(684,395,duration=1)
        py.click(684,395)
        py.write(match.group())
        py.moveTo(684,475,duration=1)
        py.click(684,475)

        # Quantidade            
        py.moveTo(684,499,duration=1)
        py.click(684,499)
        py.hotkey('ctrl','a')
        py.write(str(row["Quantidade"]))
        
        # Data
        py.moveTo(384,487,duration=1)
        py.click(384,487)
        py.write(row["Data"])
        time.sleep(5)

        # Preço da Cota
        py.moveTo(384,560,duration=1)
        py.click(384,560)
        py.hotkey('ctrl','a')
        formatted_num = "{:.2f}".format(row["Preço unitário"])
        py.write(formatted_num)
        time.sleep(60)

        # Botão Adicionar Ativo
        py.moveTo(694,694,duration=1)
        py.click()
        time.sleep(1)

        # Botão Adicionar Novo Ativo
        py.moveTo(624,634,duration=1)
        py.click()
        time.sleep(5)
