from fastapi.testclient import TestClient
from main import app, Article

client = TestClient(app)

def test_homepage_filter_articles(monkeypatch):
    mock_articles = [Article(id=11, title="Unread, unsaved", url="Test URL", source="Test Source"),
                     Article(id=2, title="Unread, saved", url="Another URL", source="Another Source", saved=True),
                     Article(id=34, title="Read, unsaved", url="Read URL", source="Read Source", read=True),
                     Article(id=55, title="Read, saved", url="Another Read URL", source="Another Read Source", read=True, saved=True),
                     Article(id=77, title="Dismissed", url="Dismissed URL", source="Dismissed Source", dismissed=True)]
    monkeypatch.setattr("main.articles", mock_articles)

    response = client.get("/")
    assert response.status_code == 200

    picks_ids = [article.id for article in response.context["picks"]]
    saved_ids = [article.id for article in response.context["saved_articles"]]

    assert picks_ids == [11]
    assert saved_ids == [2, 55]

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

def test_mark_article_as_read(monkeypatch):
    mock_articles = [Article(id=7, title="Test Article", url="Test URL", source="Test Source"),
                     Article(id=11, title="Another Article", url="Another URL", source="Another Source")]
    monkeypatch.setattr("main.articles", mock_articles)

    assert not mock_articles[1].read
    assert not mock_articles[1].saved

    response = client.post("/articles/11/mark_read", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert not mock_articles[0].saved
    assert not mock_articles[0].read
    assert mock_articles[1].read
    assert not mock_articles[1].saved

def test_dismiss_article(monkeypatch):
    mock_articles = [Article(id=5, title="Test Article", url="Test URL", source="Test Source"),
                     Article(id=8, title="Another Article", url="Another URL", source="Another Source")]
    monkeypatch.setattr("main.articles", mock_articles)

    assert not mock_articles[1].dismissed

    response = client.post("/articles/8/dismiss", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/"
    assert not mock_articles[0].dismissed
    assert mock_articles[1].dismissed
    assert not mock_articles[1].saved
    assert not mock_articles[1].read
