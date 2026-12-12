
# End-to-End Cyber Defense Lab

### Project - Threat Modeling, VAPT, SOC and Incident Response

## 1. Project Overview

This project is based on setting up a virtual cybersecurity lab to learn how cyberattacks work and how systems can be monitored and protected.

We are building the lab across four semesters, starting with the basic network setup and threat identification. In the upcoming semesters, we plan to work on vulnerability assessment, security monitoring, incident response and system hardening.

## 2. Semester III – Lab Setup and Threat Modeling

In this semester, our main focus is to build the virtual lab, understand how the machines communicate and identify possible security risks.

### Objectives
- Set up a virtual cybersecurity lab using VirtualBox.
- Create a network connecting the attacker, defender and target machines.
- Assign IP addresses and test communication between the machines.
- Identify open ports and running services.
- Capture and analyze network traffic.
- Understand possible threats using the STRIDE model.
- Assess security risks and suggest suitable controls.
- Develop a basic Python script for monitoring failed SSH login attempts.

## 3. Lab Environment

We have created three virtual machines for our lab setup.

| Machine | Role | Host-only IP |
|---|---|---|
| Kali Linux | Attacker / Security Testing | 192.168.56.10 |
| Ubuntu Server | Defender / Monitoring | 192.168.56.20 |
| Ubuntu Server | Target Machine | 192.168.56.30 |
| Windows Host | Main Host System | 192.168.56.1 |

**Virtualization Platform:** Oracle VirtualBox

**Target Web Application:** OWASP Juice Shop

All three virtual machines are connected through a host-only network (`192.168.56.0/24`). We have also configured NAT adapters for internet access.

## 4. Tools and Technologies

- **Oracle VirtualBox** – Used to create and run our virtual machines.
- **Kali Linux** – Used for authorized security testing and reconnaissance.
- **Ubuntu Server** – Used for the Defender and Target machines.
- **Nmap** – Used to identify open ports and running services.
- **Wireshark** – Used to capture and study network packets.
- **Python** – Used to develop a basic security log monitoring script.
- **SSH** – Used for remote access between virtual machines.
- **OWASP Juice Shop** – Used as the target web application for security testing.

## 5. Work Completed in Semester III

- Created and configured three virtual machines using VirtualBox.
- Set up the host-only network and assigned IP addresses to each machine.
- Tested network connectivity between the Kali, Defender and Target machines.
- Established SSH connections to the Ubuntu machines.
- Used Nmap to scan the target machine and identify open ports.
- Identified SSH (Port 22) and HTTP (Port 80) services on the target.
- Started and accessed the OWASP Juice Shop web application from Kali.
- Captured network traffic using Wireshark.
- Analyzed ICMP packets and HTTP request-response communication.
- Checked authentication logs on the Defender machine.
- Created a Python script to monitor failed SSH login attempts.
- Tested the script by generating multiple failed login attempts from Kali.
- Prepared the initial risk assessment and security control validation documents.

## 6. Security Monitoring

As part of our defensive security work, we developed a Python-based SSH login monitoring script on the Ubuntu Defender machine.

- The script continuously monitors `/var/log/auth.log`.
- It checks for failed SSH login attempts.
- It identifies the source IP address of each failed attempt.
- It maintains a count of failed attempts for each IP.
- When an IP reaches three failed attempts, the script displays a warning.

We tested this by attempting to log in to the Defender machine from Kali Linux using incorrect credentials. The script detected all three failed attempts and generated the expected warning.

This helped us understand how authentication logs can be monitored and how basic security alerts can be generated automatically.

## 7. Future Project Roadmap

The project is planned across four semesters, with each semester focusing on a different part of cybersecurity.

| Semester | Focus Area |
|---|---|
| Semester III | Virtual lab setup, network analysis, reconnaissance and threat modeling |
| Semester IV | Vulnerability assessment and authorized penetration testing |
| Semester V | SOC monitoring, security event analysis and incident response |
| Semester VI | Remediation, system hardening, retesting and final evaluation |

## 8. Project Scope and Authorization

- All testing is carried out within our own virtual lab environment.
- Kali Linux is used to perform controlled security testing against our target machine.
- The activities are intended for learning and understanding cybersecurity concepts.
- No unauthorized scanning or testing of external systems is intended.

## 9. Project Documentation

We are maintaining separate documents and records for the different activities carried out during the project.

These include:

- Network architecture and asset inventory
- IP addressing and communication details
- Reconnaissance results
- Network traffic analysis
- STRIDE threat modeling
- Risk assessment
- Security control validation
- Python monitoring script
- Screenshots and practical evidence
- Four-semester project roadmap

The main Semester III reports, technical documentation, and practical evidence have been added to the repository. Further documentation will be added as the project moves into the upcoming semesters.

## 10. Current Project Status

The core Semester III lab activities are documented as completed in the project records. These include the three-VM VirtualBox environment, network connectivity checks, Nmap reconnaissance, traffic analysis, STRIDE threat modeling, risk assessment, and basic SSH login monitoring.

The repository contains the technical documentation, validation matrix, evidence index, and four-semester roadmap. The validation matrix reflects outcomes reported in the project records; it is not an independent re-execution of every test. The 11 screenshot files are present in the evidence directory, but seven filenames have extension inconsistencies and the screenshot contents still require visual inspection. The proposed campus/enterprise architecture is a design illustration and is not deployed infrastructure. Residual risk ratings are projected assessments, not retest-confirmed results.

Remaining readiness work includes visual evidence inspection, correcting evidence filenames after confirming file formats, rehearsing the practical demonstration, and completing the presentation and viva preparation. Advanced vulnerability assessment, centralized SOC monitoring, incident response, remediation, and system hardening remain planned for later semesters.
