import requests
import pkce
import datetime
import json
from dotenv import dotenv_values

config = dotenv_values(".env")

def generateCodeVerifier():
     codeVerifier = pkce.generate_code_verifier(64)
     return codeVerifier

def generateCodeChallenge(codeVerifier):
    codeChallenge = pkce.get_code_challenge(codeVerifier)
    return codeChallenge


codeVerifier=generateCodeVerifier()
codeChallenge=generateCodeChallenge(codeVerifier)

codes_json = {
    "codes" : {
        "codeVerifier": codeVerifier,
        "codeChallenge": codeChallenge,
    }
}


with open('codes_json.json', 'w') as outfile:
    json.dump(codes_json, outfile, ensure_ascii=False, indent=2)