CNIT-381 Network Programmability and Automation Final Project
============================================================
By Aiden Hauser and Conan Hetzel

Our final project seeks to automate the configuration and management of a small network with 3 different routers connected to a core switch, which is in turn connected to an access switch. The primary method of configuration uses Ansible, which applies basic configurations, interface configurations with EIGRP, and sets up the configurations needed for RESTCONF. RESTCONF is used to gather data on each device’s interfaces and to create new loopbacks on each router in order to prove that RESTCONF can be used to configure devices. Finally, we also have an AI agent that uses Anthropic APIs to have an easy-to-use interface for managing devices on a large scale. For verification, we have a CI/CD pipeline that uses lint checks for syntax checking, and a custom verification code that verifies that no two interfaces in the network share the same IP address.

# How to Run
All playbooks can be controlled and instrumented via `orchestrator.yml`

```bash
ansible-playbook -i ../inventory/inventory.yml orchestrator.yml
```

If you would like to run specific roles, please comment out the role you don't want to run in the `orchestrator.yml`

To 

# Ansible Main Roles
## Gather Facts
The gatherfacts role logs into the devices and runs a quick ping from ansible. Next, it then runs some show commands to fully verify connectivity- printing that the device has been logged into.

## Config
The config role applies all configurations to the devices.
First it will configure the basics on the device (Hostname, MOTD).

Next, it breaks out into two seperate host configuration blocks- filtered via the inventory structure of routers versus switches.

In the switches block, it applies the base config specific to them (ip routing, trunk ports, access ports with descriptions, SVIs).
Following up the base config on the switches, it configures all of the vlans on the switches with names defined in group vars.
Finally for the switches, it filters to the core switch (RESTCONF Switch) and ensures certificates, self signs a certificate and sets trustpoint to the certificate.

In the routers block, it applies the base config specific to them (Trunk Parents, Subinterfaces).
Following up the base config on the routers, it configures EIGRP on all of the routers (Loopbacks, eigrp networks).

The last step of the config role is the services- in which on all devices it enables password encryption, NTP to google's NTP, logging buffer and finally RESTCONF (ip http secure-server, ip auth local, restconf).

## Backup
The Backup role backs up all device configs to a backup folder, in which we have backups stored and version controlled via git.


# RESTCONF
## restconf-get.py
This script uses RESTCONF to read interface information off of each device in the network and output the information in JSON format.

## restconf-put.py
This script uses RESTCONF to create a new loopback interface on each router.

# CI/DC Pipeline
This CI/CD Pipeline uses docker to build a container containing our current inventory files and a validation script. These inventory files are decrypted and their configs run through a script that checks for duplicate IP addresses.
