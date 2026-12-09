# Ansible Playbooks
This is a screenshot of the ansible output after running all playbooks.
![Ansible OK/Change/Failed Table](<./Testing Results/AnsibleRun.png>)

# Device Config Verification
### Access Switch Verification
This is the show command on a switch showing VLAN creation.
```
SAcc>show vlan br

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi1/0/2, Gi1/0/3, Gi1/0/4
10   Mgmt                             active    Gi1/0/24
20   Data                             active    
30   Voice                            active    
...
```

### Core Switch Verification
This is the show command on a switch showing trunking.
```
SCore>show int trunk

Port        Mode             Encapsulation  Status        Native vlan  
Gi1/0/1     on               802.1q         trunking      1
Gi1/0/2     on               802.1q         trunking      1
Gi1/0/3     on               802.1q         trunking      1
Gi1/0/4     on               802.1q         trunking      1

SCore>ping 10.100.10.20
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.100.10.20, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/1/2 ms
SCore>ping 10.100.10.30
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.100.10.30, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/27/107 ms
SCore>ping 10.100.10.100
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.100.10.100, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 2/2/2 ms
SCore>ping 10.100.10.200
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.100.10.200, timeout is 2 seconds:
..!!!
Success rate is 60 percent (3/5), round-trip min/avg/max = 2/2/3 ms
SCore>
```
# EIGRP Verification
This is a show command on a router showing EIGRP routing.
```
EIGRP-IPv4 Neighbors for AS(100)
H   Address                 Interface              Hold Uptime   SRTT   RTO  Q  Seq
                                                   (sec)         (ms)       Cnt Num
5   10.100.20.20            Gi0/0/0.20               14 00:28:15    1   100  0  23
4   10.100.20.30            Gi0/0/0.20               12 00:28:15    1   100  0  23
3   10.100.30.20            Gi0/0/0.30               11 00:28:17    1   100  0  25
2   10.100.30.30            Gi0/0/0.30               10 00:28:17    1   100  0  22
1   10.100.10.20            Gi0/0/0.10               11 00:28:39  653  3918  0  24
0   10.100.10.30            Gi0/0/0.10               11 00:28:39  817  4902  0  20
```

# RESTCONF Put
This is a screenshot of the 201 status code from our put .py file.
![RESTCONF PUT 201](<./Testing Results/RESTCONFPUT201.png>)

This is a screenshot the loopback created on the switch.
![Loopback on SCore](<./Testing Results/LoopbackCreated.png>)

# Github Actions
This is a screenshot of the created Github action passing:
![Github Action Failing](<./Testing Results/ActionPass.png>)

This is a screenshot of the created Github action failing:
![Github Action Failing](<./Testing Results/ActionFail.png>)
