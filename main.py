from fastapi import FastAPI
import requests

app = FastAPI()
language_code = 'en'

@app.get('/')
def read_root():
    return {"message" : "Hello from my lightweight server!"}

@app.get('/get_article/{articleName}')
def get_article(articleName: str):
    return {articleName: "This is some text that will be in article"}



