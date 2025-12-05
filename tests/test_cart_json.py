from selenium.webdriver.common.by import By
from selenium import webdriver
import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.lector_json import leer_datos_json
from utils.logger import logger
from pages.login_page import LoginPage

import time
RUTA_JSON = "datos/productos.json"

@pytest.mark.parametrize("usuario,contraseña",[("standard_user","secret_sauce")])
@pytest.mark.parametrize("nombre_producto",leer_datos_json(RUTA_JSON))
def test_cart_json(login_in_driver,usuario,contraseña,nombre_producto):
    logger.info("Iniciando test_cart_json")
    try:
        driver = login_in_driver

        LoginPage(driver).login(usuario, contraseña)

        inventory_page = InventoryPage(driver)

        # Agregar al carrito el producto
        inventory_page.agregar_producto_por_nombre(nombre_producto)

        # Abrir el carrito
        inventory_page.ir_al_carrito()

        time.sleep(1)

        # Validar el producto
        cartPage = CartPage(driver)

        assert cartPage.obtener_nombres_items_carrito() == nombre_producto
        logger.info(f"Producto '{nombre_producto}' en el carrito verificado correctamente")

    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise
    finally:
        driver.quit()

#py -m pytest tests/test_cart_json.py -v