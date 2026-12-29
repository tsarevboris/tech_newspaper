from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.requests import Request
from fastapi.templating import Jinja2Templates
from dataclasses import dataclass

@dataclass
class Article:
    title: str
    url: str
    source: str

app = FastAPI()

templates = Jinja2Templates(directory="templates")

articles = [
    Article(title="Learning <em>FastAPI</em> & Python", url="https://fastapi.tiangolo.com/", source="FastAPI"),
    Article(title="Article 2", url="https://example.com/article2", source="Example"),
    Article(title="Article 3", url="https://example.com/article3", source="Example")
]

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse(
        request = request,
        name = "articles.html",
        context = {"articles": articles}
    )
