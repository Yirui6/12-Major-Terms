#!/usr/bin/env python3.9
from flask import Flask, request, jsonify, render_template
import os
import time
from load_xlsx import load_major_terms
from chi2 import prepare_chi2_data, batch_chi2

app = Flask(__name__)
app.config["DEBUG"] = False  # Disable debug mode for security

PORT = int(os.getenv("PORT", 8000))

@app.route("/")
def index():
    """Render home page: load templates/index.html, no need to run code manually"""
    return render_template("index.html")

@app.route("/api/terms", methods=["GET"])
def get_terms_api():
    try:
        df = load_major_terms()
        terms = list(df.columns)
        return jsonify({
            "status": "success",
            "terms": terms,
            "count": len(terms)
        }), 200
    except Exception as e:
        return jsonify({"status": "failed", "error": str(e)}), 500

@app.route("/api/chi2/single", methods=["POST"])
def single_chi2_api():
    try:
        if not request.is_json:
            return jsonify({"status": "failed", "error": "Please use JSON format for the request"}), 400
        req_data = request.get_json()
        term1 = req_data.get("term1")
        term2 = req_data.get("term2")
        if not term1 or not term2:
            return jsonify({"status": "failed", "error": "term1 and term2 must be provided"}), 400
        
        df = load_major_terms()
        test_data = prepare_chi2_data(df, term1, term2)
        results = batch_chi2([(test_data, term1, term2)])
        return jsonify({
            "status": "success",
            "request_params": {"term1": term1, "term2": term2},
            "result": results[0]
        }), 200
    except Exception as e:
        return jsonify({"status": "failed", "error": str(e)}), 500

if __name__ == "__main__":
    # Local test uses Flask server; Render uses Gunicorn (no need to modify this)
    app.run(host="0.0.0.0", port=PORT, debug=False)