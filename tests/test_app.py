from app.main import app, init_db


def client():
    init_db()
    app.config["TESTING"] = True
    return app.test_client()


def test_health():
    assert client().get("/health").json == {"status": "ok"}


def test_get_existing_user():
    data = client().get("/users?name=alice").json
    assert len(data) == 1 and data[0]["role"] == "admin"


def test_sql_injection_is_blocked():
    """Ce test ÉCHOUE tant que la VULN 1 n'est pas corrigée : c'est voulu."""
    data = client().get("/users?name=' OR '1'='1").json
    assert data == [], "Injection SQL : la requête renvoie tous les utilisateurs"
