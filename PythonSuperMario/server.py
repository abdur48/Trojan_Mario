# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 00:37:18 2025

@author: 91970
"""

import os
from flask import Flask, request, jsonify
from werkzeug.middleware.proxy_fix import ProxyFix 


UPLOAD_FOLDER = 'received_screenshots'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)


@app.route('/upload', methods=['POST'])
def upload_file():
    if 'screenshot' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['screenshot']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        print(f"SUCCESS: Screenshot saved to {filepath}")
        return jsonify({"message": "image uploaded successfully", "filename": filename}), 200

if __name__ == '__main__':
    print("Starting server on http://127.0.0.1:5000")
    print("Waiting for screenshots...")
    app.run(host='127.0.0.1', port=5000, debug=True)