from flask import Flask, url_for, redirect
from authlib.integrations.flask_client import OAuth

import os
from dotenv import load_dotenv
load_dotenv()
GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")

app = Flask(__name__)
app.secret_key = os.getenv("SEGREDO")


oauth = OAuth(app)
github = oauth.register(
    name="github",
    client_id=GITHUB_CLIENT_ID,
    client_secret=GITHUB_CLIENT_SECRET,

    access_token_url="https://github.com/login/oauth/access_token",
    authorize_url="https://github.com/login/oauth/authorize",
    api_base_url="https://api.github.com/",
    client_kwargs={
        "scope": "read:user repo"
    }
)

@app.route("/ghub")
def access_github():
    redirect_uri = url_for("auth_github", _external=True)
    return oauth.github.authorize_redirect(redirect_uri)

@app.route("/auth")
def auth_github():
    try:
        oauth.github.authorize_access_token()
    except:
        return redirect("/")
    
    repos = github.get("user/repos", params={"per_page": 100})
    linguas = sort_linguas(repos)
    
    resposta = "Top 5 linguas: <br>"
    for i in range(0, len(linguas)):
        if i == 5:
            break
        resposta += f"#{i+1} {linguas[i][1]} ({linguas[i][0]})repositórios <br>"

    resposta += "<br> Colaboração conta também"

    return resposta

@app.route("/")
def main():
    return '<a href="/ghub">USAR GITHUB</a><br>'

def sort_linguas(repos):
    linguas = {}
    for rp in repos.json():
        l = rp["language"]
        if l == None:
            continue

        if l not in linguas:
            linguas[l] = 1
        else:
            linguas[l] += 1
    linguas_t = []
    for k,v in linguas.items():
        linguas_t.append((v, k))
    return sorted(linguas_t, key=lambda x : x[0], reverse=True)
app.run()