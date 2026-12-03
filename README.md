CNIT-381 Network Programmability and Automation Final Project
============================================================
By Aiden Hauser and Conan Hetzel

Our final project seeks to automate the configuration and management of a small network with 3 different routers connected to a core switch, which is in turn connected to an access switch. The primary method of configuration uses Ansible, which applies basic configurations, interface configurations with EIGRP, and sets up the configurations needed for RESTCONF. RESTCONF is used to gather data on each device’s interfaces and to create new loopbacks on each router in order to prove that RESTCONF can be used to configure devices. Finally, we also have an AI agent that uses Anthropic APIs to have an easy-to-use interface for managing devices on a large scale. For verification, we have a CI/CD pipeline that uses lint checks for syntax checking, and a custom verification code that verifies that no two interfaces in the network share the same IP address.

# Ansible Playbook Groups
## Gather Facts

## Config

## Backup

# RESTCONF
## restconf-get.py
This script uses RESTCONF to read interface information off of each device in the network and output the information in JSON format.

## restconf-put.py
This script uses RESTCONF to create a new loopback interface on each router.

# CI/DC Pipeline
This CI/CD Pipeline uses docker to build a container containing our current inventory files and a validation script. These inventory files are decrypted and their configs run through a script that checks for duplicate IP addresses.