import json
import requests

import sys
from pathlib import Path
# Add the parent directory to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Import the decryption module
from decrypt_vault import get_secret

requests.packages.urllib3.disable_warnings()

headers = {
	"Accept": "application/yang-data+json",
	"Content-type": "application/yang-data+json",
}

cisco_user = get_secret('cisco_user')
cisco_pass = get_secret('cisco_pass')
basicauth = (cisco_user, cisco_pass)


for i in range(5):
	device = ["R1", "R2", "R3", "SCore", "SAcc"][i]
	device_ip = ["10.100.10.10", "10.100.10.20", "10.100.10.30", "10.100.10.100", "10.100.10.200"][i]
	api_url = "https://" + device_ip + "/restconf/data/ietf-interfaces:interfaces"

	resp = requests.get(api_url, auth=basicauth, headers=headers, verify=False)
	print(f"Device: {device}, IP: {device_ip}")
	print(resp) # expect <Response [200]>
	print(json.dumps(resp.json(), indent=2)) # the interfaces, as JSON
