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


for i in range(3):
	device = ["R1", "R2", "R3"][i]
	device_ip = ["10.100.10.10", "10.100.10.20", "10.100.10.30"][i]
	api_url = "https://" + device_ip + "/restconf/data/ietf-interfaces:interfaces"
	
	loopback_ip = ["10.100.40.10", "10.100.50.20", "10.100.60.30"][i]

	payload = {
		"ietf-interfaces:interface": {
			"name": "Loopback1",
			"description": "Loopback Created by RESTCONF",
			"type": "iana-if-type:softwareLoopback",
			"enabled": true,
			"ietf-ip:ipv4": {
				"address": [
					{ "ip": loopback, "netmask": "255.255.255.0" }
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
	else:
		print(f"Failed to create interface. Status: {resp.status_code}")
		print(resp.text)
