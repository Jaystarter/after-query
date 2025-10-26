#!/usr/bin/env python3
from flask import Flask, jsonify, request
import logging

app = Flask(__name__)

logging.basicConfig(
    filename='/app/logs/backend.log',
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

@app.route('/api/users', methods=['GET'])
def get_users():
    app.logger.info(f"API request: /api/users from {request.remote_addr}")
    return jsonify({"users": ["alice", "bob", "charlie"], "backend": "api"}), 200

@app.route('/api/products', methods=['GET'])
def get_products():
    app.logger.info(f"API request: /api/products from {request.remote_addr}")
    return jsonify({"products": ["laptop", "mouse", "keyboard"], "backend": "api"}), 200

@app.route('/api/orders', methods=['GET'])
def get_orders():
    app.logger.info(f"API request: /api/orders from {request.remote_addr}")
    return jsonify({"orders": [1001, 1002, 1003], "backend": "api"}), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
