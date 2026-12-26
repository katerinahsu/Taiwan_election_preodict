from pathlib import Path
from flask import Flask, jsonify, render_template, request, Response
from plotly.offline import get_plotlyjs
from data_service import DataService
from future_web import register_future

BASE = Path(__file__).resolve().parent

def create_app(data_dir=None):
    app = Flask(__name__)
    data = DataService(data_dir or BASE / "data" / "processed")

    @app.errorhandler(ValueError)
    def bad_request(error):
        return jsonify({"error": str(error)}), 400

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/plotly.js")
    def plotly_script():
        return Response(get_plotlyjs(), mimetype="application/javascript",
                        headers={"Cache-Control": "public, max-age=86400"})

    @app.get("/api/overview")
    def overview():
        return jsonify(data.overview())

    @app.get("/api/areas")
    def areas():
        return jsonify(data.areas_for(request.args.get("county", ""), request.args.get("district", "")))

    @app.get("/api/trends")
    def trends():
        return jsonify(data.trends(request.args.get("county", ""), request.args.get("district", "")))

    @app.get("/api/clusters")
    def clusters():
        return jsonify(data.clusters())

    @app.get("/api/models")
    def models():
        return jsonify(data.models(int(request.args.get("year", "2024")), request.args.get("model")))

    @app.get("/api/village")
    def village():
        return jsonify(data.village(request.args.get("key", "")))

    register_future(app, BASE)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=False)
