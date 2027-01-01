from flask import Flask, request, render_template
import subprocess

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/diagnostics')
def diagnostics():
    return render_template('diagnostics.html')

@app.route('/diagnostics/ping')
def ping():
    host = request.args.get('host', '127.0.0.1')
    # Command injection: no es sanititza l'entrada
    result = subprocess.run(
        f"ping -c 1 {host}",
        shell=True,
        capture_output=True,
        text=True,
        timeout=5
    )
    return f"<pre>{result.stdout}{result.stderr}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
