import requests
import datetime
import json
from dotenv import dotenv_values

config = dotenv_values(".env")


def getUrlAuthorizationCode():

    with open('codes_json.json', encoding='utf-8') as f:
        generatedCodes = json.load(f)

    url='https://id.vk.ru/authorize'
    state = 'random_state_' + datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    params = {
        "response_type": "code",
        "client_id": config["client_id"],
        "redirect_uri": "https://oauth.vk.com/blank.html",
        "state": state,
        "code_challenge": generatedCodes["codes"]["codeChallenge"],
        "code_challenge_method" :  "S256",
        "scope" : "wall,photos"
    }

    req = requests.get(url, params=params)
    print(req.url)
    return req.url



getUrlAuthorizationCode()