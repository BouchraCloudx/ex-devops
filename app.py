from flask import Flask
import redis
import os

app = Flask(__name__)
cache = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379)


def add(a, b):
    return a + b


@app.route("/")
def hello():
    visites = cache.incr("hits")
    return f"Bonjour depuis la branche dev ! Visite numero {visites}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
