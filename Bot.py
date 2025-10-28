from selenium import webdriver
from selenium.webdriver.common.by import By
import random

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdPN1M9WkFiuqSdd-AZ5p_STKc2rcU21_O2nYDglMNQAZnyJA/viewform?pli=1"

driver = webdriver.Chrome()
driver.get(FORM_URL)

respuestas1 = ["i6", "i9","i12","i15","i18"]
respuestas2 = ["i26", "i29"]
respuestas3 = ["i37", "i40","i43","i46","i49","i52"]
respuestas4 = ["i60", "i63","i66","i69"]

respuesta1 = random.choice(respuestas1)
respuesta2 = random.choice(respuestas2)
respuesta3 = random.choice(respuestas3)
respuesta4 = random.choice(respuestas4)


opciones = driver.find_elements(By.XPATH, "//div[@role='radio']")

for opcion in opciones:
    id_attr = opcion.get_attribute("id")
    if respuesta1 in id_attr:
        opcion.click()
        break

for opcion in opciones:
    id_attr = opcion.get_attribute("id")
    if respuesta2 in id_attr:
        opcion.click()
        break

for opcion in opciones:
    id_attr = opcion.get_attribute("id")
    if respuesta3 in id_attr:
        opcion.click()
        break

for opcion in opciones:
    id_attr = opcion.get_attribute("id")
    if respuesta4 in id_attr:
        opcion.click()
        break

print(f"✅ Respuestas elegidas: {respuesta1} {respuesta2}")