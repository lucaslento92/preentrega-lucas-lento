import requests
import pytest
from utils.logger import logger

#Obtener todos los usuarios
def test_get_all_users(base_url, api_key):
    logger.info("Iniciando prueba: Obtener todos los usuarios")
    response = requests.get(f"{base_url}/2", headers=api_key)
    assert response.status_code == 200
    logger.info("Prueba finalizada: Obtener todos los usuarios")
    data = response.json()
    assert data["data"]["id"] == 2
    logger.info(f"Usuario obtenido: {data['data']}")

#Crear un nuevo usuario
def test_create_user(base_url, api_key):
    logger.info("Iniciando prueba: Crear un nuevo usuario")
    payload = {
        "name": "Lucas",
        "job": "QA Automation"
    }
    response = requests.post(base_url, json=payload, headers=api_key)
    logger.info("Prueba finalizada: Crear un nuevo usuario")
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]
    logger.info(f"Usuario creado: {data}")

#Eliminar un usuario
def test_delete_user(base_url, api_key):
    logger.info("Iniciando prueba: Eliminar un usuario")
    user_id = 2
    response = requests.delete(f"{base_url}/2", headers=api_key)
    assert response.status_code == 204
    logger.info("Prueba finalizada: Eliminar un usuario")
    logger.info(f"Usuario con ID {user_id} eliminado exitosamente")