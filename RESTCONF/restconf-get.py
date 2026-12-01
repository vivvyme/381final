import json
import requests

import sys
from pathlib import Path
# Add the parent directory to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Import the decryption module
from decrypt_vault import get_secret

requests.packages.urllib3.disable_warnings()

api_url = "https://192.168.100.10/restconf/data/ietf-interfaces:interfaces"
headers = {
	"Accept": "application/yang-data+json",
	"Content-type": "application/yang-data+json",
}

cisco_user = get_secret('cisco_user')
cisco_pass = get_secret('cisco_pass')
basicauth = (cisco_user, cisco_pass)

print(f'Auth {basicauth}')

resp = requests.get(api_url, auth=basicauth, headers=headers, verify=False)
print(resp) # expect <Response [200]>
print(json.dumps(resp.json(), indent=2)) # the interfaces, as JSON
