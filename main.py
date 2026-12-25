import os
from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    print("Someone opened the home page", flush=True)
    return {"message": "Hello from Cloud Run!", "version": 2}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
