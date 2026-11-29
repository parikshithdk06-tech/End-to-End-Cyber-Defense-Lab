
# Cybersecurity Lab Network Architecture

This diagram represents the three virtual machines configured in our Semester III cybersecurity lab using Oracle VirtualBox. They communicate through a private host-only network for controlled security testing and monitoring.

![Cybersecurity Lab Network Architecture](cybersecurity_lab_network_architecture_clean.png)

## Network Configuration

| Component | IP Address | Role |
|---|---|---|
| Windows Host | 192.168.56.1 | Host machine |
| Kali Linux | 192.168.56.10 | Attacker / Security testing |
| Ubuntu Defender | 192.168.56.20 | Security monitoring |
| Ubuntu Target | 192.168.56.30 | Target web application |
| Host-Only Network | 192.168.56.0/24 | Private VM communication |

## Virtual Machine Configuration

- Virtualization platform: Oracle VirtualBox
- Network adapter 1: NAT
- Network adapter 2: Host-Only
- Target application: OWASP Juice Shop
- Monitoring tool: Python SSH Login Monitoring Script
- Log source: `/var/log/auth.log`

## Communication Flow

1. Kali Linux performs authorized security testing against the Target VM.
2. Kali Linux generates SSH login attempts against the Defender VM.
3. The Defender monitors authentication events using system logs and a Python monitoring script.
4. The Target VM hosts OWASP Juice Shop for controlled security testing.

Each VM also has a NAT adapter for external connectivity. The diagram focuses on the host-only lab network.
