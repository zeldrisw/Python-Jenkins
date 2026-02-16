from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time 

service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.get("https://www.saucedemo.com/")
# time.sleep (2)

# Esperar y agregar Bike Light
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Bike Light")]/../../..//button'))
)

boton_agregar = driver.find_element(By.XPATH, '//div[contains(text(), "Bike Light")]/../../..//button')
boton_agregar.click()

# Esperar y agregar Onesie
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, '//div[contains(text(), "Onesie")]/../../..//button'))
)

boton_agregar = driver.find_element(By.XPATH, '//div[contains(text(), "Onesie")]/../../..//button')
boton_agregar.click()

time.sleep(2)

# Ir al carrito
icono_carritoCompra = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
icono_carritoCompra.click()

time.sleep(2)

# Checkout
boton_checkout = driver.find_element(By.ID, "checkout")
boton_checkout.click()

time.sleep(5)
