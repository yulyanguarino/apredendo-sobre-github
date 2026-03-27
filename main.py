from funcao_buscar_imagem import clica_na_imagem
import pyautogui
from time import sleep


clica_na_imagem('sistema')
clica_na_imagem('campo_usuario')
pyautogui.write('yulyan', interval=0.1)
clica_na_imagem('campo_senha')
pyautogui.write('123456', interval=0.10)
clica_na_imagem('botao_entrar')
pyautogui.click()