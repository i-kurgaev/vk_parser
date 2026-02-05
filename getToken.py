import requests
import datetime
import json
from dotenv import dotenv_values

config = dotenv_values(".env")

def getToken():

    with open('codes_json.json', encoding='utf-8') as f:
        generatedCodes = json.load(f)

    url='https://id.vk.ru/oauth2/auth'

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    state = 'random_state_' + datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    payload = {
        "grant_type" : "authorization_code",
        "code_verifier" : generatedCodes["codes"]["codeVerifier"],
        "redirect_uri": "https://oauth.vk.ru/blank.html",
        "code" :  config["auth_code"],
        "client_id": config["client_id"],
        "device_id": config["device_id"],
        "state" : state
    }

    request = requests.request("POST", url, headers=headers, data=payload)

    with open('token.json', mode='w', encoding='utf-8') as token_file:
        json.dump(request.json(), token_file, indent=2)


getToken()
















