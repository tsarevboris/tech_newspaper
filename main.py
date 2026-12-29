from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

articles = ["Article 1", "Article 2", "Article 3"]

@app.get("/", response_class=HTMLResponse)
async def html():
    html_content = "<html><body><h1>Picks</h1><ol>"

    for article in articles:
        html_content += f"<li>{article}</li>"

    html_content += "</ol></body></html>"
    return html_content
