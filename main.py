from fastapi import FastAPI
import requests

app = FastAPI()
language_code = 'en'

@app.get('/')
def read_root():
    return {"message" : "Hello from my lightweight server!"}

@app.get('/get_article/{articleName}')
def get_article(articleName: str):
    url = 'https://api.wikimedia.org/core/v1/wikipedia/en/page/' + articleName + '/bare'

    headers = {
        'Authorization': 'Bearer YOUR_ACCESS_TOKEN',
        'User-Agent': 'YOUR_APP_NAME (YOUR_EMAIL_OR_CONTACT_PAGE)'
    }

    response = requests.get(url, header = headers)
    data = response.json()

    return {articleName: "This is some text that will be in article"}



