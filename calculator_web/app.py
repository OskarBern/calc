from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        expr = data.get('expression', '')
        # Safe math eval
        result = eval(expr, {"__builtins__": None, "sqrt": math.sqrt, "pow": pow})
        return jsonify({'result': str(result)})
    except Exception:
        return jsonify({'result': 'Error'})

if __name__ == '__main__':
    app.run(debug=True)
