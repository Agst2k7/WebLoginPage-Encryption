from flask import Flask, render_template, request, session, jsonify

from api.authentication import web_auth

app = Flask(__name__)
app.secret_key = "chave_super_secreta"

@app.route("/")
def index():
       return render_template("index.html")

@app.route("/auth", methods=["POST"])
def auth():
       data = request.json
       user = data.get("user")
       pwd = data.get("pwd")
       if (web_auth(user, pwd)):
              session["user"] = user
              return jsonify({"success": True})
       else:
              return jsonify({"success": False}), 401




@app.route("/userpainel")
def userpainel():
       return render_template("userpainel.html")

if __name__ == "__main__":
       app.run(debug=True)
