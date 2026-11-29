# Rules of Engagement and Testing Boundaries

## 1. Purpose

These rules define the authorized scope, limitations, and safety guidelines for all cybersecurity testing activities conducted as part of the End-to-End Cyber Defense Lab project.

## 2. Authorized Environment

All practical testing activities are restricted to the controlled VirtualBox lab environment.

The authorized systems are:

| System | IP Address | Role |
|---|---|---|
| Kali Linux | 192.168.56.10 | Attacker / Testing VM |
| Ubuntu Defender | 192.168.56.20 | Security Monitoring VM |
| Ubuntu Target | 192.168.56.30 | Target VM |

## 3. Permitted Activities

The following activities are permitted within the lab:

- Network connectivity testing using ping.
- Service discovery using Nmap.
- Authorized SSH connectivity testing.
- Packet capture and analysis using Wireshark.
- Monitoring authentication logs.
- Simulating failed SSH login attempts against the lab Defender VM.
- Testing the OWASP Juice Shop application within the lab.
- Documenting findings and evaluating security controls.

## 4. Restricted Activities

The following activities are outside the project scope:

- Scanning or attacking public IP addresses without authorization.
- Testing college, organizational, or third-party systems without written permission.
- Accessing data belonging to other users.
- Performing destructive attacks or intentionally damaging systems.
- Disrupting networks or services outside the isolated lab environment.
- Sharing credentials or sensitive information.

## 5. Safety Measures

- Use dedicated virtual machines for testing.
- Keep testing within the authorized lab network.
- Take VM snapshots before major configuration changes.
- Use test accounts and non-sensitive data.
- Record testing activities and observations.
- Stop testing if an activity affects systems outside the intended lab.

## 6. Scope Limitations

The current Semester III work focuses on lab setup, network analysis, reconnaissance, threat modeling, risk assessment, and basic security monitoring.

Advanced exploitation, full SIEM deployment, and complete incident response workflows are planned for later semesters.

## 7. Conclusion

These rules establish clear testing boundaries and ensure that all project activities are conducted responsibly, safely, and within the authorized virtual cybersecurity environment.
