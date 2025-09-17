import os.path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
import pyautogui as pg

driver = webdriver.Chrome()
driver.get("https://www.instagram.com/accounts/login/")
driver.maximize_window()
sleep(3)
caminho = os.path.abspath("propaganda.jpeg")
usuario = "login_usuario"
senha = "senha_usuario"
perfil = "https://www.instagram.com/direct/t/000000000000000/"
alvo  = ["https://www.instagram.com/p/DOtnnA5AUvc/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==",
         "Sua marca precisa de uma identidade visual para ser irreconhecível a primeira vista! conheça nossos serviços."]

user = driver.find_element(By.XPATH, "//input[@class='_aa4b _add6 _ac4d _ap35']")
password = driver.find_element(By.XPATH, "//input[@type='password']")
entrar = driver.find_element(By.XPATH, "//button[@class=' _aswp _aswr _aswu _asw_ _asx2']")
user.send_keys(usuario)
password.send_keys(senha)
entrar.click()
sleep(5)
driver.get(perfil)
sleep(5)
declinar = driver.find_element(By.XPATH, "//button[@class='_a9-- _ap36 _a9_1']")
declinar.click()
box = driver.find_element(By.XPATH, "//div[@class='xzsf02u x1a2a7pz x1n2onr6 x14wi4xw x1iyjqo2 x1gh3ibb xisnujt xeuugli x1odjw0f notranslate']")
sleep(5)
pg.click(x=1220, y=681)
sleep(7)
pg.write(caminho)
pg.press("enter")
sleep(1)
box.send_keys(alvo[1], Keys.ENTER)
#box.send_keys(alvo)
while True:
    pass
