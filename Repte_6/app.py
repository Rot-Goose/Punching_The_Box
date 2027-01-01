from flask import Flask, request, render_template, render_template_string, redirect, session, url_for, send_from_directory

app = Flask(__name__)
app.secret_key = "kali_UoC_TfG"

ADMIN_USER = "adminUOC"
ADMIN_PASS = "UOC2026_AdMiN!"
BACKUP_DIR = "/app/backup"

@app.route('/')
def index():
    return render_template('index.html')

## 1 
@app.route('/backup/')
@app.route('/backup/<path:filename>')
def backup(filename='config.txt'):
    return send_from_directory(BACKUP_DIR, filename)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        u = request.form.get('username', '')
        p = request.form.get('password', '')
        if u == ADMIN_USER and p == ADMIN_PASS:
            session['role'] = 'admin'
            session['user'] = u
            return redirect(url_for('admin'))
        error = "Credencials incorrectes"
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/admin')
def admin():
    if session.get('role') != 'admin':
        return redirect(url_for('login'))
    return render_template('admin.html')

# 2
@app.route('/admin/greet')
def greet():
    if session.get('role') != 'admin':
        return redirect(url_for('login'))
    name = request.args.get('name', 'Admin')
    rendered = render_template_string(f"<h2>Hola {name}!</h2>")
    return render_template('greet.html', name=name, rendered=rendered)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
