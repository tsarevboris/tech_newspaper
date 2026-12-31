from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.requests import Request
from fastapi.templating import Jinja2Templates
from dataclasses import dataclass

@dataclass
class Article:
    id: int
    title: str
    url: str
    source: str
    saved: bool = False
    read: bool = False
    dismissed: bool = False

app = FastAPI()

templates = Jinja2Templates(directory="templates")

articles = [
    Article(id=1, title="Learning <em>FastAPI</em> & Python", url="https://fastapi.tiangolo.com/", source="FastAPI"),
    Article(id=2, title="Article 2", url="https://example.com/article2", source="Example"),
    Article(id=3, title="Article 3", url="https://example.com/article3", source="Example")
]

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    picks = [article for article in articles if not article.saved and not article.read and not article.dismissed]
    saved_articles = [article for article in articles if article.saved]

    return templates.TemplateResponse(
        request = request,
        name = "articles.html",
        context = {"picks": picks, "saved_articles": saved_articles}
    )

@app.post("/articles/{article_id}/save")
async def save_article(article_id: int):
    for article in articles:
        if article.id == article_id:
            article.saved = True
            return RedirectResponse(url="/", status_code=303)
    
    raise HTTPException(status_code=404, detail="Article not found")

@app.post("/articles/{article_id}/mark_read")
async def mark_article_as_read(article_id: int):
    for article in articles:
        if article.id == article_id:
            article.read = True
            return RedirectResponse(url="/", status_code=303)
    
    raise HTTPException(status_code=404, detail="Article not found")
    
@app.post("/articles/{article_id}/dismiss")
async def dismiss_article(article_id: int):
    for article in articles:
        if article.id == article_id:
            article.dismissed = True
            return RedirectResponse(url="/", status_code=303)
    
    raise HTTPException(status_code=404, detail="Article not found")