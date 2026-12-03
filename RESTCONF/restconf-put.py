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


device = "SCore"
device_ip = "10.100.10.100"
api_url = "https://" + device_ip + "/restconf/data/ietf-interfaces:interfaces"

loopback_ip = "10.100.40.10"

payload = {
	"ietf-interfaces:interface": {
		"name": "Loopback4",
		"description": "Loopback Created by RESTCONF",
		"type": "iana-if-type:softwareLoopback",
		"enabled": True,
		"ietf-ip:ipv4": {
			"address": [
				{ "ip": loopback_ip, "netmask": "255.255.255.0" }
			]
		}
	}
}


resp = requests.post(
	api_url,
	auth=basicauth,
	headers=headers,
	data=json.dumps(payload),
	verify=False
)

print(f"Device: {device}, IP: {device_ip}")
if resp.status_code == 201:
	print("Loopback interface created successfully.")
	print(resp.status_code)
else:
	print(f"Failed to create interface. Status: {resp.status_code}")
	print(resp.text)
