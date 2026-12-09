from app import app

def test_home():
    assert app.test_client().get("/").status_code == 200

def test_search():
    assert app.test_client().get("/?q=Quloq").status_code == 200
