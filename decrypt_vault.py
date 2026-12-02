
import subprocess
import yaml
from pathlib import Path

# Find the directory containing this Python script
BASE_DIR = Path(__file__).resolve().parent

# Define paths to the encrypted variables and vault password
VAULT_FILE = BASE_DIR / "inventory" / "group_vars" / "all.yml"
PASSWORD_FILE = BASE_DIR / ".vaultpass"

def load_auth():
    """Decrypt the Ansible Vault file using a password read as text."""

    # Read the password as a regular text file
    with open(PASSWORD_FILE, "r", encoding="utf-8") as f:
        vault_password = f.read().strip()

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