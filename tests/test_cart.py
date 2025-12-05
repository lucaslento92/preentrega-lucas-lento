from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.logger import logger
from pages.login_page import LoginPage

@pytest.mark.parametrize("usuario, contraseña", [("standard_user", "secret_sauce")])
def test_cart(login_in_driver, usuario, contraseña):
    logger.info("Iniciando test_cart")
    try:
        driver = login_in_driver
        
        LoginPage(driver).login(usuario, contraseña)

        inventory_page = InventoryPage(driver)
        #Agregar un producto al carrito
        inventory_page.agregar_primer_producto()
        #Ir al carrito
        inventory_page.ir_al_carrito()
        #Validar producto en el carrito
        cart_page = CartPage(driver)

        productos_en_carrito = cart_page.obtener_items_carrito()
        #assert len(productos_en_carrito) == 1
        assert False, "Fallo intencional para probar captura de pantalla"

        #logger.info("Producto en el carrito verificado correctamente")
    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise

#py -m pytest tests/test_cart.py -v