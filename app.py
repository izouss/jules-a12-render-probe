"""Tiny build-status API used by the project dashboard."""
from flask import Flask, jsonify, abort

app = Flask(__name__)

BUILDS = {
    "main": {"status": "passing", "coverage": 91},
    "release": {"status": "passing", "coverage": 88},
}


@app.get("/api/build/<branch>")
def build_status(branch):
    if branch not in BUILDS:
        abort(404)
    data = BUILDS[branch]
    return jsonify(data)


@app.get("/api/health")
def health():
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run()
