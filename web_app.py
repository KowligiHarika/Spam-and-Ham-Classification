from flask import Flask, request, render_template_string
from app import predict

app = Flask(__name__)
PAGE = """<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Spam Classifier</title><style>body{font:16px Arial;max-width:760px;margin:40px auto;padding:0 18px;background:#f4f6fa;color:#1f2937}.card{background:white;padding:24px;border-radius:12px;box-shadow:0 2px 12px #0001}textarea{width:100%;min-height:110px;padding:10px;box-sizing:border-box}button{padding:10px 18px;background:#2056a5;color:white;border:0;border-radius:6px} .result{padding:12px;background:#eef4ff;border-radius:8px;margin-top:18px}</style></head><body><div class="card"><h1>Spam and Ham Classifier</h1><p>Enter a message to classify it as spam or ham. This is a small educational model trained on a tiny demo dataset.</p><form method="post"><textarea name="message" required placeholder="Type a sample message...">{{message}}</textarea><p><button>Classify message</button></p></form>{% if result %}<div class="result"><b>Prediction:</b> {{result|upper}}</div>{% endif %}<p><small>Demo only — not a production spam filter.</small></p></div></body></html>"""
@app.get("/health")
def health(): return "ok", 200
@app.route("/", methods=["GET", "POST"])
def index():
    message = request.form.get("message", "")
    result = predict(message) if request.method == "POST" and message.strip() else None
    return render_template_string(PAGE, message=message, result=result)
