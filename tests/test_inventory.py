from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import pytest
from pages.inventory_page import InventoryPage
from utils.logger import logger
from pages.login_page import LoginPage

@pytest.mark.parametrize("usuario, contraseña", [("standard_user", "secret_sauce")])
def test_inventory(login_in_driver, usuario, contraseña):
    logger.info("Iniciando test_inventory")
    try:
        driver = login_in_driver

        LoginPage(driver).login(usuario, contraseña)

        inventory_page = InventoryPage(driver)

        #Verificar titulo de la página de inventario
        logger.info("Verificando el título de la página de inventario")
        assert driver.title == "Swag Labs"
        logger.info("Título verificado correctamente")
        #Verifica que hay productos visibles
        logger.info("Verificando que hay productos visibles en la página de inventario")        
        assert len(inventory_page.obtener_productos()) > 0, "No hay productos visibles"
        logger.info("Productos visibles verificados correctamente")
        #Verificar carrito de compras vacio
        logger.info("Verificando que el carrito de compras está vacío al iniciar sesión")
        assert inventory_page.obtener_contador_carrito() == 0, "El carrito de compras no está vacío al iniciar sesión"
        logger.info("Carrito de compras vacío verificado correctamente")
        #Agrega producto al carrito
        logger.info("Agregando el primer producto al carrito")
        assert inventory_page.agregar_primer_producto() is inventory_page, "No se pudo agregar el primer producto al carrito"
        logger.info("Producto agregado al carrito correctamente")
        #Verifica que el contador del carrito incrementa 1
        contador_actual = inventory_page.obtener_contador_carrito() 
        assert contador_actual == 1, f"El contador del carrito debería mostrar '1', pero muestra '{contador_actual}'"
        logger.info("Contador del carrito verificado correctamente")
    except Exception as e:
        print(f"Error en test_inventory: {e}")
        raise
    finally:
        driver.quit()

#py -m pytest tests/test_inventory.py -v