"""Tiny build-status API used by the project dashboard."""
from flask import Flask, jsonify

app = Flask(__name__)

BUILDS = {
    "main": {"status": "passing", "coverage": 91},
    "release": {"status": "passing", "coverage": 88},
}


@app.get("/api/build/<branch>")
def build_status(branch):
    data = BUILDS[branch]
    return jsonify(data)


@app.get("/api/health")
def health():
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run()
