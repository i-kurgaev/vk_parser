import requests
import json
import datetime
from dotenv import dotenv_values

def refreshToken():

    config = dotenv_values(".env")

    with open('token.json', encoding='utf-8') as f:
        token_json = json.load(f)

    url = 'https://id.vk.ru/oauth2/auth'

    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
    }

    state = 'random_state_' + datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    payload = {
        "grant_type" : "refresh_token",
        "refresh_token" : token_json["refresh_token"],
        "client_id" : config["client_id"],
        "device_id" : config["device_id"],
        "state" : state,

    }

    response = requests.request("POST", url, headers=headers, data=payload)

    with open('token.json', mode='w', encoding='utf-8') as token_file:
        json.dump(response.json(), token_file, indent=2)

    print(response.json)


refreshToken()