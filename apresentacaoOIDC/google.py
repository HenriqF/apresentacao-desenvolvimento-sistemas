from flask import Flask, redirect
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
    return oauth.google.authorize_redirect("http://127.0.0.1:5000/auth")

@app.route("/auth")
def auth_google():
    # tok = oauth.google.authorize_access_token()
    # return(tok)
    try:
        user = oauth.google.authorize_access_token().get("userinfo") 
        return f'Autenticado! <br> {user["name"]} <br> {user["email"]}'
    except:
        return redirect("/")

@app.route("/")
def main():
    return '<a href="/login">USAR GOOGLE PARA AUTENTICAR</a><br>'

app.run(debug=True)