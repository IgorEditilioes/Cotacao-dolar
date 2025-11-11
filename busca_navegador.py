import pyautogui
import time
import webbrowser
from datetime import datetime

# 1️⃣ Abre o navegador
webbrowser.open("https://www.google.com")
time.sleep(3)  # tempo para o site carregar

# 2️⃣ Digita algo na barra de pesquisa
pyautogui.write("Cotacao Dolar", interval=0.1)
time.sleep(1)

# 3️⃣ Pressiona Enter para buscar
pyautogui.press("enter")
time.sleep(3)

# 4️⃣ Tira um print da tela
data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
screenshot_nome = f"screenshot_{data_hora}.png"

pyautogui.screenshot(screenshot_nome)
print(f"📸 Captura de tela salva como: {screenshot_nome}")
