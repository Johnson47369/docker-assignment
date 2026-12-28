import os
import hashlib
from flask import Flask, request, render_template_string
import redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
db = redis.Redis(host=redis_host, port=6379, decode_responses=True)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 500px; margin: 50px auto; text-align: center; background: #fff0f5; }
        .card { background: white; padding: 25px; border-radius: 12px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }
        input { padding: 10px; margin: 8px; width: 80%; border: 1px solid #ccc; border-radius: 6px; }
        button { padding: 10px 20px; background: #e91e63; color: white; border: none; border-radius: 6px; cursor: pointer; font-size: 16px; }
        ul { text-align: left; margin-top: 20px; }
    </style>
</head>
<body>
    <div class="card">
        <h1>❤️ Love Calculator ❤️</h1>
        <form method="POST">
            <input type="text" name="name1" placeholder="First Name" required><br>
            <input type="text" name="name2" placeholder="Second Name" required><br>
            <button type="submit">Calculate Compatibility</button>
        </form>
        {% if result %}
            <h2>{{ result }}</h2>
        {% endif %}
        <h3>Recent Calculations (Stored Persistently):</h3>
        <ul>
            {% for item in history %}
                <li>{{ item }}</li>
            {% endfor %}
        </ul>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        n1 = request.form.get("name1", "").strip()
        n2 = request.form.get("name2", "").strip()
        pair = f"{n1.lower()}+{n2.lower()}"
        score = (int(hashlib.sha256(pair.encode()).hexdigest(), 16) % 51) + 50
        result = f"{n1} ❤️ {n2} = {score}% Match!"
        db.lpush("love_history", result)

    history = db.lrange("love_history", 0, 9)
    return render_template_string(HTML_TEMPLATE, result=result, history=history)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=False)

