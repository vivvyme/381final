import os
import subprocess
import yaml
from pathlib import Path

# Find the directory containing this Python script
BASE_DIR = Path(__file__).resolve().parent

# Define paths to the encrypted variables and vault password
VAULT_FILE = BASE_DIR / "inventory" / "group_vars" / "all.yml"
PASSWORD_FILE = BASE_DIR / ".vaultpass"

def get_vault_password():
    """Get the vault password from the environment or local password file."""

    # GitHub Actions or another environment can provide this variable.
    vault_password = os.environ.get("VAULT_PASS")

    if vault_password:
        return vault_password

    # Fall back to the local .vaultpass file.
    if PASSWORD_FILE.is_file():
        return PASSWORD_FILE.read_text(encoding="utf-8").strip()

    raise RuntimeError(
        "No Ansible Vault password found. Set VAULT_PASS "
        "or provide a .vaultpass file."
    )

def load_auth():
    """Decrypt the Ansible Vault file using a password read as text."""

    
    vault_password = get_vault_password()

    # Pass the password to Ansible Vault through stdin
    result = subprocess.run(
        [
            "ansible-vault",
            "decrypt",
            "--output", "-",
            "--vault-password-file", "/dev/stdin",
            str(VAULT_FILE)
        ],
        input=vault_password + "\n",
        capture_output=True,
        text=True
    )

    # Error catcher
    if result.returncode != 0:
        print("Vault decryption failed:")
        print(result.stderr)
        raise RuntimeError("Unable to decrypt vault file")

    # Returns the yaml as a dictionary
    return yaml.safe_load(result.stdout)

# Returns a specific value based on given key
def get_secret(key):
    secrets = load_auth()

    if key not in secrets:
        raise KeyError(f"Secret '{key}' not found")

    return secrets[key]



def load_config(CONFIG_FILE):
    """Decrypt the Ansible Vault file using a password read as text."""

    vault_password = get_vault_password()

    # Pass the password to Ansible Vault through stdin
    result = subprocess.run(
        [
            "ansible-vault",
            "decrypt",
            "--output", "-",
            "--vault-password-file", "/dev/stdin",
            str(CONFIG_FILE)
        ],
        input=vault_password + "\n",
        capture_output=True,
        text=True
    )

    # Error catcher
    if result.returncode != 0:
        print("Vault decryption failed:")
        print(result.stderr)
        raise RuntimeError("Unable to decrypt vault file")

    # Returns the yaml as a dictionary
    return yaml.safe_load(result.stdout)



#print(load_config(BASE_DIR / "inventory" / "group_vars" / "routers.yml"))
#print(load_config(BASE_DIR / "inventory" / "group_vars" / "switches.yml"))