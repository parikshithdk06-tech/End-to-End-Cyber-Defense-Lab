# Semester III Project Progress Report

## 1. Project Title

End-to-End Cyber Defense Lab – Threat Modeling, VAPT, SOC and Incident Response

## 2. Project Overview

The project focuses on developing a virtual cybersecurity environment to understand network security, threat identification, traffic analysis, security monitoring, and incident response.

Semester III focuses on establishing the lab infrastructure and completing the initial security analysis.

## 3. Work Completed

### A. Virtual Lab Setup
- Installed and configured Oracle VirtualBox.
- Created three virtual machines:
  - Kali Linux – Attacker
  - Ubuntu Server – Defender
  - Ubuntu Server – Target
- Configured NAT and Host-Only networking.
- Assigned host-only IP addresses to the virtual machines.

### B. Network Configuration and Testing
- Verified communication between virtual machines using ping.
- Tested SSH connectivity.
- Verified HTTP access to the target web application.

### C. Reconnaissance and Attack Surface Analysis
- Performed Nmap service discovery against the target.
- Identified SSH on port 22 and HTTP on port 80.
- Verified the target web application using curl.
- Identified exposed services and potential attack surfaces.

### D. Network Traffic Analysis
- Captured network traffic using dumpcap.
- Analyzed ICMP packets using Wireshark.
- Analyzed HTTP/TCP communication.
- Established an initial network traffic baseline.

### E. Security Monitoring
- Created a Python SSH authentication monitoring script.
- Monitored failed login attempts through Ubuntu authentication logs.
- Successfully generated a warning after three failed attempts.
- Verified the events in the Defender authentication logs.

### F. Threat and Risk Analysis
- Identified potential threats using the STRIDE methodology.
- Prepared a risk assessment and risk register.
- Identified preventive, detective, and corrective security controls.

### G. Documentation and Project Management
- Created a GitHub repository.
- Organized project documentation into folders.
- Added network architecture and technical documentation.
- Prepared a four-semester project roadmap.
- Prepared security control validation documentation.

## 4. Tools and Technologies Used

| Tool | Purpose |
|---|---|
| Oracle VirtualBox | Virtual lab infrastructure |
| Kali Linux | Authorized security testing |
| Ubuntu Server | Defender and target systems |
| Nmap | Network reconnaissance |
| Wireshark | Packet analysis |
| dumpcap | Packet capture |
| tshark | Command-line packet analysis |
| Python | SSH log monitoring |
| GitHub | Version control and documentation |
| OWASP Juice Shop | Web application testing target |

## 5. Current Project Status

Semester III infrastructure and major technical activities have been implemented and tested.

Documentation and evidence collection have been completed and organized in the project repository. The remaining work is final presentation preparation, practical demonstration rehearsal, and viva preparation.

## 6. Future Work

- Semester IV: Vulnerability assessment and penetration testing.
- Semester V: SOC monitoring, alert investigation, and incident response.
- Semester VI: Remediation, system hardening, retesting, and final evaluation.

## 7. Conclusion

Semester III established the foundation for the End-to-End Cyber Defense Lab. The virtual environment, network communication, reconnaissance, traffic analysis, threat modeling, risk assessment, and basic SSH monitoring activities provide a foundation for the advanced security activities planned in subsequent semesters.
