import os
from flask import Flask, jsonify, request
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "SUPABASE_URL and SUPABASE_KEY must be set in your environment or .env file"
    )

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({"message": "Flask + Supabase starter is running"})


# Example: GET /todos  -> reads all rows from a "todos" table
@app.route("/todos", methods=["GET"])
def get_todos():
    response = supabase.table("todos").select("*").execute()
    return jsonify(response.data)


# Example: POST /todos  -> inserts a new row into the "todos" table
# Body: { "task": "Buy milk" }
@app.route("/todos", methods=["POST"])
def create_todo():
    payload = request.get_json(silent=True) or {}
    task = payload.get("task")

    if not task:
        return jsonify({"error": "task field is required"}), 400

    response = supabase.table("todos").insert({"task": task}).execute()
    return jsonify(response.data), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)
