import socket

from flask import Flask, render_template_string
import redis

app = Flask(__name__)

# Serviço Redis criado no Docker Swarm
r = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True
)

TEMPLATE = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="3">
    <title>PedidoRápido</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f0f4f8;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .card {
            background: white;
            padding: 40px;
            border-radius: 16px;
            text-align: center;
            box-shadow: 0 4px 20px rgba(0,0,0,.1);
        }

        h1 {
            color: #2563eb;
        }

        .count {
            font-size: 5rem;
            font-weight: bold;
            color: #0ea5e9;
        }

        .host {
            color: #16a34a;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>🐳 PedidoRápido</h1>

        <p>Total de acessos</p>

        <div class="count">
            {{ count }}
        </div>

        <p class="host">
            Respondido por:
            <strong>{{ host }}</strong>
        </p>
    </div>
</body>
</html>
"""


@app.route("/")
def index():
    count = r.incr("visitas")
    host = socket.gethostname()

    return render_template_string(
        TEMPLATE,
        count=count,
        host=host
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )