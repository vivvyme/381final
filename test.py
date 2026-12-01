
import subprocess
import yaml
from pathlib import Path

# Find the directory containing this Python script
BASE_DIR = Path(__file__).resolve().parent

# Define paths to the encrypted variables and vault password
VAULT_FILE = BASE_DIR / "passwd.yml"
PASSWORD_FILE = BASE_DIR / ".vaultpass.txt"

def load_secrets():
    """Decrypt the Ansible Vault file and load its YAML variables."""

    result = subprocess.run(
        [
            "ansible-vault",
            "decrypt",
            "--output", "-",
            "--vault-password-file", str(PASSWORD_FILE),
            str(VAULT_FILE)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    # Convert decrypted YAML into a Python dictionary
    variables = yaml.safe_load(result.stdout)

    return variables


# Load the variables
secrets = load_secrets()

print(f'variables: {secrets}')

# Access individual variables
username = secrets["username"]
password = secrets["password"]

print(f'Username: {username}')
print(f'Password: {password}')
