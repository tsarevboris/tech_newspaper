from fastapi.testclient import TestClient
from main import app, Article

client = TestClient(app)

def test_save_unknown_article(monkeypatch):
    monkeypatch.setattr("main.articles", [])

    response = client.post("/articles/999/save")
    assert response.status_code == 404
    assert response.json() == {"detail": "Article not found"}

def test_save_article(monkeypatch):
    mock_articles = [Article(id=10, title="Test Article", url="Test URL", source="Test Source"),
                     Article(id=42, title="Another Article", url="Another URL", source="Another Source")]
    monkeypatch.setattr("main.articles", mock_articles)
    
    assert not mock_articles[0].saved
    assert not mock_articles[1].saved

    response = client.post("/articles/42/save", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert not mock_articles[0].saved
    assert mock_articles[1].saved

def test_save_article_twice(monkeypatch):
    mock_articles = [Article(id=13, title="Test Article", url="Test URL", source="Test Source")]
    monkeypatch.setattr("main.articles", mock_articles)

    assert not mock_articles[0].saved

    response = client.post("/articles/13/save", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert mock_articles[0].saved

    response = client.post("/articles/13/save", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert mock_articles[0].saved
