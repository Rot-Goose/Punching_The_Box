from flask import Flask, render_template, send_from_directory, Response

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/robots.txt')
def robots():
    return Response(
        "User-agent: *\nDisallow: /backup_old/\nDisallow: /secret_files/\n",
        mimetype='text/plain'
    )

@app.route('/backup_old/')
def backup_old():
    return "<h1>404</h1><p>Aquest directori ja no existeix.</p>", 404

@app.route('/secret_files/')
def secret_files():
    return """
    <h1>Arxius de backup</h1>
    <ul>
        <li><a href="/secret_files/backup.tar.gz">backup.tar.gz</a></li>
        <li><a href="/secret_files/.env">.env</a></li>
    </ul>
    """

@app.route('/secret_files/<path:filename>')
def download_file(filename):
    return send_from_directory('secret_files', filename)

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
