from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello Pak Ini Aplikasi Python Flask milik Samuel 2802390911"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True,host='0.0.0.0',port=port)
