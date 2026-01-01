from flask import Flask, jsonify
from flask_cors import CORS
from mangum import Mangum  # لتحويل Flask لـ serverless

app = Flask(__name__)
CORS(app)  # لو عايز يسمح بالطلبات من أي مكان

@app.route('/')
@app.route('/home')
@app.route('/about')
def any_page():
    return "success"

@app.route('/api')
def api():
    return jsonify({"status": "success"})

@app.route('/<path:any_path>')
def catch_all(any_path):
    return "success"

handler = Mangum(app)  # لازم لتحويل Flask لـ serverless

