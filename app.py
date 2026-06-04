from flask import Flask, jsonify, request
app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"message":"Hello from Copilot example"})

@app.route("/health")
def health():
    return jsonify({"status":"ok"})

if __name__=="__main__":
    app.run(debug=True)

@app.route("/greet")
def greet():
    name = request.args.get("name", "friend")
    return jsonify({"greeting": f"Hello, {name}!"})
