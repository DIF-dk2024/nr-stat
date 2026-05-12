import os
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_from_directory, session


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ALLOWED_EXTENSIONS = {".csv", ".txt"}

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")


def configured_password() -> str:
    # For local testing only. On Render, set DATA_DROPDOWN_PASSWORD in Environment.
    return os.environ.get("DATA_DROPDOWN_PASSWORD", "demo123")


def list_data_files() -> list[str]:
    if not DATA_DIR.exists():
        return []
    files = []
    for path in DATA_DIR.iterdir():
        if path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS:
            files.append(path.name)
    return sorted(files)


def is_allowed_filename(filename: str) -> bool:
    path = DATA_DIR / filename
    try:
        path.resolve().relative_to(DATA_DIR.resolve())
    except ValueError:
        return False
    return path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/unlock")
def unlock():
    payload = request.get_json(silent=True) or {}
    password = str(payload.get("password", ""))
    if not password or password != configured_password():
        session.pop("data_unlocked", None)
        return jsonify({"ok": False, "error": "Wrong password"}), 403
    session["data_unlocked"] = True
    return jsonify({"ok": True, "files": list_data_files()})


@app.get("/api/data-files")
def data_files():
    if not session.get("data_unlocked"):
        return jsonify({"ok": False, "error": "Data menu is locked"}), 403
    return jsonify({"ok": True, "files": list_data_files()})


@app.get("/api/data/<path:filename>")
def data_file(filename: str):
    if not session.get("data_unlocked"):
        return jsonify({"ok": False, "error": "Data menu is locked"}), 403
    if not is_allowed_filename(filename):
        return jsonify({"ok": False, "error": "File not found"}), 404
    return send_from_directory(DATA_DIR, filename, as_attachment=False)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
