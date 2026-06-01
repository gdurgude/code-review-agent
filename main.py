from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from github_client import get_pr_diff
from reviewer import review_code
import json

app = FastAPI()

class PRRequest(BaseModel):
    pr_url: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>Code Review Agent</title>
            <style>
                body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }
                input { width: 100%; padding: 10px; margin: 10px 0; font-size: 16px; }
                button { padding: 10px 20px; background: #2ea44f; color: white; border: none; font-size: 16px; cursor: pointer; border-radius: 5px; }
                pre { background: #f6f8fa; padding: 20px; border-radius: 5px; overflow-x: auto; }
            </style>
        </head>
        <body>
            <h1>Code Review Agent</h1>
            <p>Paste a GitHub PR URL below to get an AI code review</p>
            <input type="text" id="pr_url" placeholder="https://github.com/owner/repo/pull/1" />
            <button onclick="review()">Review PR</button>
            <pre id="result">Your review will appear here...</pre>
            <script>
                async function review() {
                    const pr_url = document.getElementById('pr_url').value;
                    document.getElementById('result').innerText = 'Reviewing...';
                    const response = await fetch('/review', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ pr_url })
                    });
                    const data = await response.json();
                    document.getElementById('result').innerText = JSON.stringify(data, null, 2);
                }
            </script>
        </body>
    </html>
    """

@app.post("/review")
def review(request: PRRequest):
    try:
        diff = get_pr_diff(request.pr_url)
        result = review_code(diff)
        return json.loads(result)
    except Exception as e:
        return {"error": str(e)}