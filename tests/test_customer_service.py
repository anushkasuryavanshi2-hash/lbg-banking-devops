
import sys
import importlib
from pathlib import Path


def test_customer_service_health():
    service_path = Path(__file__).resolve().parent.parent / "customer-service"

    if str(service_path) not in sys.path:
        sys.path.insert(0, str(service_path))

    sys.modules.pop("app", None)
    sys.modules.pop("db", None)

    service_module = importlib.import_module("app")
    client = service_module.app.test_client()

    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["service"] == "Customer Service"
    assert data["status"] == "running"
