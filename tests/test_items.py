from fastapi.testclient import TestClient

# Importamos todo lo necesario desde la estructura de carpetas profesionales
from app.main import app
from app.database import FAKE_DB
from app.items.dependencies import get_admin_token

client = TestClient(app)

def test_read_items_empty():
    """1. GET inicial: la base de datos está vacía"""
    response = client.get("/items/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_item_validation_error():
    """2. POST inválido: error 422 (Validación de schemas.py)"""
    payload = {"name": "ab", "price": -10}
    response = client.post("/items/?token=super-secreto", json=payload)
    assert response.status_code == 422

def test_create_item_success():
    """3. POST correcto usando Override y limpieza manual explícita"""  
    
    # Ejecutar la acción
    payload = {"sku":"PROD1,
    "name": "Teclado Mecánico", "price": 85.50
    }
    response = client.post("/items/?token=super-secreto", json=payload)
    
    # Validar resultados
    assert response.status_code == 201
    assert response.json()["name"] == "Teclado Mecánico"
    assert len(FAKE_DB) == 1  # Accedemos directo a database.py
    
def test_create_item_invalid_sku_length
     payload= {
        "sku": "ABC",
        "name": "Teclado Mecanico",
        "price": 85.50 
     }
     response= client.post("/items/?token=super-secreto", json=payload)

     assert response.status_code==422
     
    FAKE_DB.clear()

def test_get_item_not_found():
    response = client.get("/items/999")

    assert response.status_code==404
    assert response.json()["detail"] == "item no encontrado"

def test_create_item_invalid_sku_length():

    payload = {
        "name": "Mouse Optico",
        "price": 25. 0,
        "sku": "ABC"
    }
    response = client.post(
        "/items/?token=super-secreto".
        json=playload
    )

    assert response.status_code == 422
    assert len(FAKE_DB) == 0

def test_workflow_create_and_get_item():
    payload = {"name": "Monitor 24", "price": 199.99, "sku": "MON24"}
    post_response = client.post ("/items/?token=super-secreto", json=payload)
    assert post_response.status_code== 201

    created_id = post_response.json()["id"]

    get_response = client.get(f"/items/{created_id}")

    assert get_response.status_code==200
    assert get_response.jso9n()["name"] == "Monitor 24"
    assert get_response.json()["sku"]== "MON24"

    FAKE_DB.clear()