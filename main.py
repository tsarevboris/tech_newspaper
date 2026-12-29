from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")
async def root():
    return {"Hello": "World"}

@app.get("/html/", response_class=HTMLResponse)
async def html():
    return """
    <html>
        <body>
        <h1>List of Items</h1>
        <ol>
            <li>Item 1</li>
            <li>Item 2</li>
            <li>Item 3</li>
        </ol>
        </body>
    </html>
    """
