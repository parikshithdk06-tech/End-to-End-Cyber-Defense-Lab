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

The following inventory retains the original assets, roles, and security-importance ratings. The added classification and CIA ratings are an impact-based assessment for this lab environment; they do not represent the result of a penetration test.

| Asset | Purpose | Security Importance (existing assessment) | Information Classification | Confidentiality | Integrity | Availability | Operational Criticality |
|---|---|---|---|---|---|---|---|
| Kali Linux VM | Performs authorized reconnaissance and testing | High | Internal | Medium | High | Medium | Medium |
| Ubuntu Defender VM | Collects and monitors authentication logs | High | Confidential (authentication logs and security alerts) | High | High | High | High |
| Ubuntu Target VM | Hosts the intentionally vulnerable Juice Shop application | High | Internal (lab application and test data) | Medium | High | High | High |
| Windows Host | Runs VirtualBox and manages the virtual environment | High | Internal (lab configuration) | Medium | High | High | High |
| Host-Only Network | Enables communication between lab systems | High | Internal (private lab addressing and traffic) | Medium | High | High | High |

### 4.1 Information Classification Levels

The classification levels used in this assessment are:

- **Public:** Information approved for unrestricted public release. No lab asset or operational record is classified as Public in this inventory.
- **Internal:** Lab configuration, private IP addressing, application test data, and network information intended for project use and not for unrestricted public distribution.
- **Confidential:** Security-sensitive information such as authentication logs, security alerts, and findings that could help someone target the lab systems. Access should be limited to authorized project members.

The classification describes the sensitivity of information handled by an asset, not the operating system's security strength.

### 4.2 CIA Impact Rating Method

Confidentiality, Integrity, and Availability are rated separately according to the impact that compromise of the asset could have on the lab.

- **High:** Compromise could seriously affect security monitoring, trusted evidence, sensitive security information, or the ability to conduct the lab.
- **Medium:** Compromise could disrupt a supporting activity or expose internal lab information, but the impact is more limited.
- **Low:** Compromise would have limited impact on the lab's objectives.

These ratings are qualitative impact ratings, not measured vulnerability scores.

### 4.3 CIA Assessment and Justification

| Asset | Confidentiality Justification | Integrity Justification | Availability Justification |
|---|---|---|---|
| Kali Linux VM | Medium: May contain scan results and security findings that should remain within the authorized project team. | High: Altered commands, tools, or test results could invalidate assessment activities and evidence. | Medium: Its loss interrupts testing, but other lab components may remain available. |
| Ubuntu Defender VM | High: Authentication logs and security alerts can reveal usernames, access patterns, and defensive details. | High: Modified or deleted logs could undermine detection and incident investigation. | High: Loss of the monitoring system interrupts the lab's defensive monitoring objective. |
| Ubuntu Target VM | Medium: The intentionally vulnerable application may contain lab test data and application information. | High: Unauthorized changes could invalidate test conditions and results. | High: Its loss prevents planned target-application testing and validation. |
| Windows Host | Medium: Lab configuration and VM management information should be restricted to the project owner and authorized users. | High: Changes to the host or VM configuration could affect all virtual machines and the reliability of the lab. | High: If the host is unavailable, the VirtualBox lab cannot run. |
| Host-Only Network | Medium: Captured traffic and private addressing may reveal internal lab details. | High: Unauthorized network changes could redirect, interrupt, or manipulate communication between lab systems. | High: Network failure prevents communication and testing between the virtual machines. |

### 4.4 Overall Criticality

- **High criticality:** Ubuntu Defender, Ubuntu Target, Windows Host, and Host-Only Network because they support core monitoring, target testing, VM operation, and lab connectivity.
- **Medium criticality:** Kali Linux because it is essential for authorized testing activities, but its temporary unavailability does not necessarily stop the defender and target systems from operating.

The operational criticality rating considers the effect of an asset's loss on the lab workflow. It is distinct from the original security-importance rating retained in the inventory.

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

The extended asset assessment classifies the lab's information and evaluates confidentiality, integrity, availability, and operational criticality. These ratings provide a documented basis for prioritizing security controls and future risk assessment.
