from flask import Flask, request, jsonify
import logging
import random


logging.getLogger('werkzeug').setLevel(logging.ERROR)
app = Flask(__name__)


@app.route('/random/weighted', methods=['POST'])
def weightedRandom():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({'success': False, 'error': 'Invalid request body'}), 400

    items = data.get('items')
    weights = data.get('weights')

    # Validate input
    if not isinstance(items, list) or not items:
        return jsonify({'success': False, 'error': 'Invalid items'}), 400

    if not isinstance(weights, list) or len(items) != len(weights):
        return jsonify({'success': False, 'error': 'Invalid weights'}), 400

    if not all(isinstance(weight, (int, float)) and not isinstance(weight, bool)
               and weight >= 0 for weight in weights):
        return jsonify({'success': False, 'error': 'Weights must be non-negative numbers'}), 400

    if sum(weights) <= 0:
        return jsonify({'success': False, 'error': 'Total weight must be greater than zero'}), 400

    # Select a random item using weights
    selectedItem = random.choices(items, weights=weights, k=1)[0]

    return jsonify({
        'success': True,
        'data': selectedItem
    })


if __name__ == '__main__':
    app.run(port=5289)