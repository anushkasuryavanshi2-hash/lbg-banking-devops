
import sys
from pathlib import Path

SERVICE_PATH = Path(__file__).resolve().parent.parent / "account-service"

if str(SERVICE_PATH) not in sys.path:
    sys.path.insert(0, str(SERVICE_PATH))

# Avoid reusing another service's app/db modules.
sys.modules.pop("app", None)
sys.modules.pop("db", None)

from app import app


def test_account_service_health():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["service"] == "Account Service"
    assert data["status"] == "running"
