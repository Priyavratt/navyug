"""
Flask web server for Dot-Dash Decoder
"""

from flask import Flask, render_template, request, jsonify
from decoder import decode_api

app = Flask(__name__)


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/decode', methods=['POST'])
def decode_endpoint():
    """API endpoint for decoding encrypted strings"""
    data = request.get_json()
    
    if not data or 'input' not in data:
        return jsonify({'error': 'Missing input field'}), 400
    
    encrypted_string = data['input']
    result = decode_api(encrypted_string)
    
    if 'error' in result:
        return jsonify(result), 400
    
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
