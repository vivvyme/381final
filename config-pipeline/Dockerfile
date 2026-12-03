
FROM python:3.11-slim

WORKDIR /app

# Install Ansible and Python dependencies
COPY config-pipeline/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir ansible-core

# Copy the generator and template
COPY config-pipeline/generate.py ./config-pipeline/generate.py
COPY config-pipeline/template.j2 ./config-pipeline/template.j2

# Copy the vault decryption helper
COPY decrypt_vault.py ./decrypt_vault.py

# Copy encrypted configuration files
COPY inventory/group_vars/ ./inventory/group_vars/

# Run from the pipeline directory
WORKDIR /app/config-pipeline

CMD ["python", "generate.py"]
