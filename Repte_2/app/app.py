import os
import subprocess
import uuid
from flask import Flask, request, render_template_string

app = Flask(__name__)

UPLOAD_DIR = "/app/uploads"
THUMB_DIR = "/app/static/thumbs"

HTML = """
<!doctype html>
<html lang="ca">
<head>
  <meta charset="utf-8">
  <title>Thumbnails UOCTube - Repte 2</title>
  <style>
    body { font-family: Arial, sans-serif; background: #f4f6f9; color: #222; max-width: 700px; margin: 36px auto; padding: 0 16px; }
    .box { background: #fff; padding: 20px 24px; border-radius: 8px; border-top: 4px solid #2E3A69; box-shadow: 0 4px 14px rgba(0,0,0,0.08); }
    h1, h2 { color: #2E3A69; margin-top: 0; }
    label { display: block; margin-top: 12px; font-weight: bold; }
    input, select { margin-top: 5px; padding: 7px 10px; border: 1px solid #bbb; border-radius: 4px; }
    button { margin-top: 16px; padding: 9px 15px; background: #2E3A69; color: #fff; border: 0; border-radius: 4px; cursor: pointer; }
    button:hover { background: #FF9900; color: #111; }
    pre { background: #111; color: #eee; padding: 12px; border-radius: 5px; overflow-x: auto; white-space: pre-wrap; }
    img { margin-top: 12px; max-width: 100%; border: 1px solid #ddd; }
  </style>
</head>
<body>
  <div class="box">
    <h1>Thumbnails UOCTube</h1>
    <p>Tria una imatge i posa l'amplada en píxels per fer la miniatura.</p>

    <form method="post">
      <label for="image">Imatge</label>
      <select name="image" id="image">
        {% for f in files %}
          <option value="{{ f }}" {% if f == img %}selected{% endif %}>{{ f }}</option>
        {% endfor %}
      </select>

      <label for="width">Amplada (px)</label>
      <input type="text" name="width" id="width" value="{{ w }}">

      <div>
        <button type="submit">Generar</button>
      </div>
    </form>

    {% if out is not none %}
      <h2>Sortida</h2>
      <pre>{{ cmd }}

{{ out }}</pre>
    {% endif %}

    {% if thumb %}
      <h2>Miniatura</h2>
      <img src="{{ thumb }}" alt="miniatura">
    {% endif %}
  </div>
</body>
</html>
"""


def get_files():
    if not os.path.exists(UPLOAD_DIR):
        return []
    res = []
    for name in sorted(os.listdir(UPLOAD_DIR)):
        p = os.path.join(UPLOAD_DIR, name)
        if os.path.isfile(p):
            res.append(name)
    return res


@app.route("/", methods=["GET", "POST"])
def index():
    files = get_files()
    img = files[0] if files else "sample.png"
    w = "150"
    out = None
    cmd = None
    thumb = None

    if request.method == "POST":
        img = request.form.get("image") or img
        w = request.form.get("width", "150")
        fname = uuid.uuid4().hex[:8] + ".png"
        out_file = os.path.join(THUMB_DIR, fname)
        src_file = os.path.join(UPLOAD_DIR, img)

        cmd = f"convert {src_file} -resize {w}x {out_file}"

        try:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
            out = (r.stdout or "") + (r.stderr or "")
            if r.returncode == 0 and os.path.isfile(out_file):
                thumb = "/static/thumbs/" + fname
        except subprocess.TimeoutExpired:
            out = "Timeout"

    return render_template_string(HTML, files=files, img=img, w=w, out=out, cmd=cmd, thumb=thumb)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
