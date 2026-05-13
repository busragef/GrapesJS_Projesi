from flask import Flask, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    with open("index.html", "r", encoding="utf-8") as file:
        return file.read()

@app.route('/save', methods=['POST'])
def save():
    data = request.json
    html_content = data.get('gjs-html', '')
    css_content = data.get('gjs-css', '')

    with open("output.html", "w", encoding="utf-8") as file:
        file.write(f"<!DOCTYPE html>\n<html>\n<head>\n<style>{css_content}</style>\n</head>\n<body>\n{html_content}\n</body>\n</html>")

    return {"status": "success"}, 200

if __name__ == '__main__':
    app.run(port=5000)