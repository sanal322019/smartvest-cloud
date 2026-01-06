from flask import Flask, request, jsonify

app = Flask(__name__)

# ---- LIVE DATA STORAGE ----
data = {
    "steps": 0,
    "breath": 0,
    "map": ""
}

# ---- API FOR UPDATING DATA ----
@app.route("/update", methods=["POST"])
def update():
    body = request.json
    data["steps"] = body.get("steps", 0)
    data["breath"] = body.get("breath", 0)
    data["map"] = body.get("map", "")
    return {"status": "ok"}

# ---- API TO READ DATA (OPTIONAL) ----
@app.route("/data")
def get_data():
    return jsonify(data)

# ---- MAIN WEBPAGE ----
@app.route("/")
def home():
    return f"""
    <h1>Smart Vest Dashboard</h1>

    <p><b>Steps (Roll Count):</b> {data['steps']}</p>

    <p><b>Breath Count (Valley Count):</b> {data['breath']}</p>

    <p>
        <b>Location:</b><br>
        <a href='{data['map']}' target='_blank'>
            Open GPS in Google Maps
        </a>
    </p>
    """

# ---- START SERVER ----
if __name__ == "__main__":
    app.run(debug=True)
