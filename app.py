from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response

@app.route("/bitrix", methods=["GET", "OPTIONS"])
def bitrix_proxy():
    if request.method == "OPTIONS":
        return jsonify({}), 200
    webhook = request.args.get("webhook")
    method  = request.args.get("method")
    if not webhook or not method:
        return jsonify({"error": "Missing webhook or method"}), 400
    base = webhook.rstrip("/")
    params = {k: v for k, v in request.args.items() if k not in ("webhook", "method")}
    try:
        response = requests.get(f"{base}/{method}.json", params=params, timeout=10)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def home():
    return "CRIZAC Bot Proxy is running ✅"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
