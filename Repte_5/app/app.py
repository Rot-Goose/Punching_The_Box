import base64
import json
import os
from flask import Flask, make_response, render_template_string, request

app = Flask(__name__)

FLAG = os.environ.get("FLAG", "flag: c00k13_m4n1pul4t10n_4dm1n")
COOKIE_NAME = "session_data"

HTML = """
<!doctype html>
<html lang="ca">
<head>
  <meta charset="utf-8">
  <title>Portal UOCTube - Repte 5</title>
  <style>
    body { font-family: Arial, sans-serif; background: #f4f6f9; color: #222; max-width: 700px; margin: 36px auto; padding: 0 16px; }
    .box { background: #fff; padding: 20px 24px; border-radius: 8px; border-top: 4px solid #2E3A69; box-shadow: 0 4px 14px rgba(0,0,0,0.08); }
    h1, h2 { color: #2E3A69; margin-top: 0; }
    label { display: block; margin-top: 12px; font-weight: bold; }
    input, select { margin-top: 5px; padding: 7px 10px; border: 1px solid #bbb; border-radius: 4px; width: 100%; box-sizing: border-box; max-width: 340px; }
    button { margin-top: 16px; padding: 9px 15px; background: #2E3A69; color: #fff; border: 0; border-radius: 4px; cursor: pointer; }
    button:hover { background: #FF9900; color: #111; }
    .btn-sec { background: #666; margin-left: 8px; }
    .btn-sec:hover { background: #444; color: #fff; }
    .error { color: #b00020; font-weight: bold; margin-top: 12px; }
    .notice { background: #eef2f7; padding: 12px; border-radius: 5px; margin-top: 14px; }
    pre { background: #111; color: #eee; padding: 12px; border-radius: 5px; overflow-x: auto; white-space: pre-wrap; }
  </style>
</head>
<body>
  <div class="box">
    <h1>Portal UOCTube</h1>

    {% if not logged_in %}
      <p>Inicia sessió amb el teu usuari per accedir al panell.</p>

      {% if error %}
        <div class="error">{{ error }}</div>
      {% endif %}

      <form method="post">
        <label for="username">Usuari</label>
        <input type="text" name="username" id="username" value="{{ username or '' }}" required>

        <label for="password">Contrasenya</label>
        <input type="password" name="password" id="password" required>

        <div>
          <button type="submit">Entrar</button>
        </div>
      </form>
    {% else %}
      <p>Sessió iniciada com a <strong>{{ user }}</strong> (rol: <strong>{{ role }}</strong>).</p>

      {% if is_admin %}
        <h2>Panell d'administració</h2>
        <pre>{{ flag }}</pre>
      {% else %}
        <div class="notice">
          Accés estàndard. Només el rol <strong>admin</strong> pot consultar la informació restringida.
        </div>
      {% endif %}

      <form method="post" style="display:inline;">
        <input type="hidden" name="action" value="logout">
        <button type="submit" class="btn-sec">Tancar sessió</button>
      </form>
    {% endif %}
  </div>
</body>
</html>
"""


def encode_session(user, role):
    raw = json.dumps({"user": user, "role": role}).encode("utf-8")
    return base64.b64encode(raw).decode("ascii")


def decode_session(token):
    if not token:
        return None
    try:
        raw = base64.b64decode(token.encode("ascii"), validate=True).decode("utf-8")
        data = json.loads(raw)
        if isinstance(data, dict) and "user" in data and "role" in data:
            return str(data["user"]), str(data["role"])
    except Exception:
        return None
    return None


@app.route("/", methods=["GET", "POST"])
def index():
    error = None
    username = ""

    if request.method == "POST":
        action = request.form.get("action")
        if action == "logout":
            resp = make_response(
                render_template_string(HTML, logged_in=False, error=None, username="")
            )
            resp.delete_cookie(COOKIE_NAME)
            return resp

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            error = "Cal indicar usuari i contrasenya."
        elif username.lower() == "admin":
            error = "El compte d'administrador no pot iniciar sessió directament des d'aquest formulari."
        else:
            token = encode_session(username, "user")
            resp = make_response(
                render_template_string(
                    HTML,
                    logged_in=True,
                    user=username,
                    role="user",
                    is_admin=False,
                    flag="",
                )
            )
            resp.set_cookie(COOKIE_NAME, token, httponly=False)
            return resp

        return render_template_string(
            HTML, logged_in=False, error=error, username=username
        )

    session_info = decode_session(request.cookies.get(COOKIE_NAME))
    if session_info:
        user, role = session_info
        is_admin = role == "admin"
        return render_template_string(
            HTML,
            logged_in=True,
            user=user,
            role=role,
            is_admin=is_admin,
            flag=FLAG if is_admin else "",
        )

    return render_template_string(HTML, logged_in=False, error=error, username=username)

@app.route("/favicon.ico")
def favicon():
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
