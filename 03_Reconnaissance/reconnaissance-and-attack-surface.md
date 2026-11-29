
# Network Reconnaissance and Attack Surface Analysis

## 1. Introduction

Network reconnaissance is the process of collecting information about systems, devices, and services within a network. It helps identify potential entry points that may require security assessment.

In this project, reconnaissance was performed using Kali Linux against the Ubuntu Target VM within the authorized VirtualBox cybersecurity lab.

## 2. Lab Environment

| Component | Details |
|---|---|
| Attacker Machine | Kali Linux |
| Attacker IP | 192.168.56.10 |
| Target Machine | Ubuntu Server |
| Target IP | 192.168.56.30 |
| Network | VirtualBox Host-Only |
| Reconnaissance Tool | Nmap |
| Web Testing Tool | curl |

## 3. Reconnaissance Activities

### 3.1 Network Reachability

The Target VM was checked for network connectivity from Kali Linux.

Command:

`ping 192.168.56.30`

Result:

The Target VM responded to ICMP requests, confirming network reachability.

### 3.2 Port and Service Discovery

Nmap was used to identify open ports and running services on the Target VM.

Command:

`nmap -sV 192.168.56.30`

Observed results:

| Port | State | Service | Observation |
|---|---|---|---|
| 22/tcp | Open | SSH | OpenSSH 8.9p1 Ubuntu |
| 80/tcp | Open | HTTP | Web application accessible |

The scan also reported 998 closed ports among the default 1,000 most common TCP ports scanned.

### 3.3 Web Application Verification

The Target VM hosts the OWASP Juice Shop web application.

Command:

`curl -I http://192.168.56.30/`

Observed result:

`HTTP/1.1 200 OK`

This confirmed that the web application was reachable and responding to HTTP requests.

## 4. Attack Surface Identification

The attack surface consists of the network services and application interfaces that could potentially be targeted by an attacker.

| Exposed Component | Potential Risk | Security Consideration |
|---|---|---|
| SSH - Port 22 | Unauthorized login attempts | Strong authentication and access restrictions |
| HTTP - Port 80 | Web application attacks | Input validation and secure application configuration |
| OWASP Juice Shop | Application-level security weaknesses | Vulnerability assessment and security testing |

These are potential attack surfaces identified through reconnaissance. Their presence does not confirm that a vulnerability exists.

## 5. Key Findings

1. The Target VM was reachable from the Kali Attacker VM.
2. SSH was accessible on TCP port 22.
3. HTTP was accessible on TCP port 80.
4. The OWASP Juice Shop web application returned an HTTP 200 OK response.
5. Nmap identified the exposed services and provided an initial view of the Target VM's network attack surface.

## 6. Conclusion

Network reconnaissance helped identify the accessible services and potential attack surfaces of the Target VM. The findings provide a foundation for future vulnerability assessment, penetration testing, and security hardening activities.
