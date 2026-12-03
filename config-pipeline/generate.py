import sys, ipaddress
from pathlib import Path
import yaml
from jinja2 import Template

import sys
from pathlib import Path
# Add the parent directory to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from decrypt_vault import load_config



BASE_DIR = Path(__file__).resolve().parent.parent

ROUTERS = Path(BASE_DIR / "inventory" / "group_vars" / "routers.yml")
SWITCHES = Path(BASE_DIR / "inventory" / "group_vars" / "switches.yml")



SCRIPT_DIR = Path(__file__).resolve().parent

TEMPLATE = SCRIPT_DIR / "template.j2"
OUT = SCRIPT_DIR / "configs"

def load_intent():
    routing = load_config(ROUTERS)
    switching = load_config(SWITCHES)

    return {
        **routing,
        **switching
    }

def validate(intent):
    errors, seen = [], {}

    def check_ip(ip, location):
        try:
            parsed = ipaddress.ip_interface(ip)
        except ValueError:
            errors.append(f"{location}: invalid IP {ip}")
            return

        # Compare host IPs, not network prefixes
        address = str(parsed.ip)

        if address in seen:
            errors.append(
                f"duplicate IP {address} on {location} and {seen[address]}"
            )
        else:
            seen[address] = location

    # Validate router loopbacks
    for router, addresses in intent.get("loopbacks", {}).items():
        for index, address in enumerate(addresses):
            ip = f"{address['ip']}/{ipaddress.ip_network('0.0.0.0/' + address['mask']).prefixlen}"
            check_ip(ip, f"{router} Loopback{index}")

    # Validate router subinterfaces
    for router, interfaces in intent.get("router_subinterfaces", {}).items():
        parent = intent.get("router_trunk_parent", "")
        for intf in interfaces:
            vlan = intf["vlan"]
            check_ip(
                intf["ip"],
                f"{router} {parent}.{vlan}"
            )

    # Validate switch SVIs
    for switch, interfaces in intent.get("switch_svis", {}).items():
        for intf in interfaces:
            check_ip(
                intf["ip"],
                f"{switch} {intf['name']}"
            )

    return errors

def subnet_mask(cidr):
    return str(ipaddress.ip_interface(cidr).netmask)

def main():
    intent = load_intent()

    errors = validate(intent)

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    tmpl = Template(TEMPLATE.read_text())
    OUT.mkdir(exist_ok=True)

    devices = (
        list(intent.get("loopbacks", {}).keys())
        + list(intent.get("switch_svis", {}).keys())
    )

    for device in devices:
        cfg = tmpl.render(
            device=device,
            intent=intent,
            subnet_mask=subnet_mask
        )

        (OUT / f"{device}.cfg").write_text(cfg)

        print(f"--- configs/{device}.cfg ---")
        print(cfg)

    print(f"OK - generated {len(devices)} device config(s)")
    
if __name__ == "__main__":
    main()