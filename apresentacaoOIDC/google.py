from flask import Flask, url_for, session, redirect
from authlib.integrations.flask_client import OAuth

import os
from dotenv import load_dotenv
load_dotenv()
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOLGE_CLIENT_SECRET = os.getenv("GOOLGE_CLIENT_SECRET")

app = Flask(__name__)
app.secret_key = os.getenv("SEGREDO")


oauth = OAuth(app)
google = oauth.register(
    name="google",
    client_id = GOOGLE_CLIENT_ID,
    client_secret = GOOLGE_CLIENT_SECRET,


    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={
        "scope": "openid profile email"
    }
)

@app.route("/login")
def login_google():
    redirect_uri = url_for("auth_google", _external=True)
    return oauth.google.authorize_redirect(redirect_uri)

@app.route("/auth")
def auth_google():
    user = oauth.google.authorize_access_token().get("userinfo") 
    if user:
        session["user"] = user
    return redirect("/")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

@app.route("/")
def main():
    user = session.get("user")

    if not user:
        return '<a href="/login">USAR GOOGLE PARA FAZER LOGIN</a><br>'


    return f'seu nome: {user["name"]} {user["email"]} <br> <a href="/logout">sair</a>'


app.run(debug=True)