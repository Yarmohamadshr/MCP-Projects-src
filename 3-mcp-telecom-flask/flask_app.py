import os
import threading
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

load_dotenv()

from client.claude_mcp_client import ClaudeMCPClient

app = Flask(__name__)

# Single shared client instance
client = ClaudeMCPClient()
client_lock = threading.Lock()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/connect", methods=["POST"])
def connect():
    try:
        with client_lock:
            if not client.connected:
                client.connect()
        return jsonify({"status": "connected", "tools": [t["name"] for t in client.available_tools]})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/query", methods=["POST"])
def query():
    data = request.get_json()
    user_query = data.get("query", "").strip()

    if not user_query:
        return jsonify({"error": "Empty query"}), 400

    if not client.connected:
        return jsonify({"error": "Not connected to MCP server. Please connect first."}), 400

    try:
        result = client.run_query_sync(user_query)
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "connected": client.connected,
        "tools": [t["name"] for t in client.available_tools] if client.connected else []
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000, threaded=True, use_reloader=False)
