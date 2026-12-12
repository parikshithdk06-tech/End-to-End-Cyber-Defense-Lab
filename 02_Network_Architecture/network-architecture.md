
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

---

## Proposed Campus / Enterprise Network Architecture (Design Only)

> **Status: Proposed reference architecture — NOT implemented in the current Semester III VirtualBox lab.**
>
> This design extends the principles of the existing lab to a small campus or enterprise environment. It is included to demonstrate how network segmentation, controlled access, application hosting, and centralized security monitoring could be organized. The components and network zones below are conceptual; no claim is made that these VLANs, firewalls, SIEM components, or enterprise services have been deployed or tested.

### Proposed Architecture Diagram

```mermaid
flowchart TB
    Internet((Internet))
    Edge[Perimeter Firewall]
    Core[Core Network Switch / Router]

    Internet --> Edge --> Core

    subgraph DMZ["DMZ / Public Services Zone"]
        WAF[WAF / Reverse Proxy]
        Web[Public Web Application]
        WAF --> Web
    end

    subgraph USER["User Network - VLAN 10"]
        Users[Staff and Student Devices]
    end

    subgraph SERVER["Internal Server Network - VLAN 20"]
        App[Application Servers]
        DB[(Database Server)]
        App --> DB
    end

    subgraph SOC["Security Monitoring Network - VLAN 30"]
        SIEM[Central SIEM / Log Server]
        IDS[Network IDS Sensor]
        Analyst[SOC Analyst Workstation]
        SIEM --> Analyst
    end

    subgraph TEST["Authorized Security Testing Zone - VLAN 40"]
        Tester[Approved Security Testing Workstation]
    end

    Core --> WAF
    Core --> Users
    Core --> App
    Core --> SIEM
    Core --> IDS
    Core --> Tester

    Users -->|Approved application access| WAF
    Users -->|Authorized internal services| App
    Web -->|Restricted backend connection| App

    Edge -.->|Security events| SIEM
    Core -.->|Network telemetry / mirrored traffic| IDS
    IDS -->|Alerts| SIEM
    App -.->|System and application logs| SIEM
    DB -.->|Audit logs| SIEM
    WAF -.->|Access and security logs| SIEM
    Tester -.->|Authorized tests only, subject to approval| App
```

### Proposed Network Zones

| Zone | Example VLAN | Purpose | Main security boundary |
|---|---:|---|---|
| DMZ / Public Services |  — | Hosts public-facing services behind a WAF or reverse proxy | Only explicitly permitted inbound and backend traffic |
| User Network | 10 | Staff and student endpoints | Restrict access to approved applications and services |
| Internal Server Network | 20 | Application and database servers | Permit only required service-to-service connections |
| Security Monitoring Network | 30 | SIEM, IDS sensor, and SOC analyst workstation | Restrict administrative access; centralize security telemetry |
| Authorized Security Testing Zone | 40 | Approved assessment workstation(s) | Isolate testing and allow only explicitly authorized targets |

The VLAN numbers are illustrative design labels, not existing VLAN configuration from the VirtualBox lab.

### Proposed Communication and Monitoring Flow

1. External traffic reaches the perimeter firewall. Only approved public services are forwarded to the DMZ.
2. The WAF or reverse proxy filters and forwards permitted web requests to the public application.
3. User devices access internal applications only through approved network rules.
4. Application servers communicate with database servers only on required ports and protocols.
5. Firewalls, servers, applications, and network sensors send relevant logs or alerts to the security monitoring network.
6. The SIEM correlates collected events for SOC review and alert triage.
7. Security testing workstations operate only with written authorization, a defined scope, and controlled access to designated targets.

### Relationship to the Implemented Semester III Lab

| Capability | Implemented VirtualBox lab | Proposed campus / enterprise design |
|---|---|---|
| Security testing system | Kali Linux VM (192.168.56.10) | Approved testing workstation in isolated testing zone |
| Defensive monitoring | Ubuntu Defender VM (192.168.56.20) with Python SSH log monitoring | Central SIEM, IDS, and SOC analyst workflow |
| Target application | Ubuntu Target VM (192.168.56.30) hosting OWASP Juice Shop | DMZ web service and/or internal application servers |
| Network separation | VirtualBox Host-Only Network (192.168.56.0/24) | Separate VLANs and firewall-enforced zones |
| Internet connectivity | NAT adapter on each VM | Controlled perimeter firewall and approved egress |
| Traffic visibility | Wireshark, dumpcap, and tshark | Network telemetry and IDS sensor, with packet capture as required |

### Design Considerations

- Apply least privilege and deny-by-default rules between network zones.
- Expose only required services; do not permit direct public access to internal databases or monitoring interfaces.
- Protect administrative interfaces with strong authentication and restricted management access.
- Synchronize system clocks so logs can be correlated during investigations.
- Define log retention, access permissions, and backup requirements for the SIEM.
- Obtain written authorization and define scope before any vulnerability assessment or penetration test.
- Validate firewall rules, segmentation, logging, and alert delivery before treating the proposed design as operational.

