# Cybersecurity Lab Setup and Asset Inventory

## 1. Objective

The objective of this setup is to create a controlled virtual cybersecurity environment for network analysis, reconnaissance, threat modeling, and security monitoring.

The lab was implemented using Oracle VirtualBox with three virtual machines connected through a Host-Only Network.

## 2. Virtual Lab Environment

The lab consists of the following systems:

| Virtual Machine | Operating System | Hostname | IP Address | Role |
|---|---|---|---|---|
| Kali Attacker | Kali Linux | kali-attacker | 192.168.56.10 | Authorized security testing |
| Ubuntu Defender | Ubuntu Server 22.04.5 | soc-defender | 192.168.56.20 | Security monitoring and log analysis |
| Ubuntu Target | Ubuntu Server 22.04.5 | target-node | 192.168.56.30 | Target system hosting OWASP Juice Shop |

The Windows host uses the Host-Only Network adapter address 192.168.56.1.

## 3. Network Configuration

The virtual machines communicate through the VirtualBox Host-Only Network.

- Network address: 192.168.56.0/24
- Subnet mask: 255.255.255.0
- Host address: 192.168.56.1
- Kali attacker: 192.168.56.10
- Ubuntu defender: 192.168.56.20
- Ubuntu target: 192.168.56.30

Each virtual machine also has a NAT network adapter for internet connectivity.

The Host-Only Network allows communication between the host and virtual machines without exposing the lab services directly to the external physical network. However, the lab is not completely air-gapped because NAT connectivity is enabled.

## 4. Asset Inventory and Classification

| Asset | Purpose | Security Importance |
|---|---|---|
| Kali Linux VM | Performs authorized reconnaissance and testing | High |
| Ubuntu Defender VM | Collects and monitors authentication logs | High |
| Ubuntu Target VM | Hosts the intentionally vulnerable Juice Shop application | High |
| Windows Host | Runs VirtualBox and manages the virtual environment | High |
| Host-Only Network | Enables communication between lab systems | High |

## 5. Communication Paths

The following communication paths were tested:

1. Kali to Defender: ICMP connectivity and SSH access.
2. Kali to Target: ICMP connectivity, SSH access, HTTP access, and service discovery.
3. Defender to Kali and Target: Network connectivity verified using ping.
4. Windows Host to the virtual machines: Host-Only Network connectivity is available.

## 6. Security Tools Used

| Tool | Purpose |
|---|---|
| Oracle VirtualBox | Virtual machine management |
| Kali Linux | Authorized security testing |
| Nmap | Network reconnaissance and service discovery |
| Wireshark | Network traffic analysis |
| dumpcap | Packet capture |
| tshark | Command-line packet analysis |
| Python | SSH authentication log monitoring |
| Ubuntu Server | Defender and target environments |
| OWASP Juice Shop | Web application security testing target |

## 7. Conclusion

The virtual cybersecurity lab was configured with separate attacker, defender, and target systems. IP addressing and communication between the virtual machines were verified. This environment provides the foundation for Semester III network analysis, threat modeling, risk assessment, and security monitoring activities.
