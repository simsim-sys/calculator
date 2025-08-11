from flask import Flask, render_template, request, jsonify
import time

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    expression = data.get('expression', '')

    time.sleep(1.5)  # simulate delay

    if '+' in expression or '-' in expression:
        result = "I loved her"
    elif '*' in expression or '/' in expression:
        result = "I loved her"
    else:
        result = "I missed her"

    try:
        safe_expr = expression.replace(' ', '')
        allowed_chars = set('0123456789+-*/.')
        if not set(safe_expr).issubset(allowed_chars):
            raise ValueError("Invalid characters")

        eval_result = eval(safe_expr)
        result = f"The answer is {eval_result}"
    except:
        pass

    return jsonify({'result': result})


if __name__ == "__main__":
    app.run(debug=True)
