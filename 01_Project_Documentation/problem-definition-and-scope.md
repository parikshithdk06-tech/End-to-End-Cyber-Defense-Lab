# Project Problem Definition and Scope

## 1. Project Title

End-to-End Cyber Defense Lab – Threat Modeling, VAPT, SOC and Incident Response

## 2. Project Background

Cybersecurity is an important requirement for modern organizations because networks, applications, and digital systems face threats such as unauthorized access, information disclosure, data tampering, and service disruption.

Understanding these threats requires practical experience with network infrastructure, security analysis, threat identification, monitoring, and incident response.

This project aims to develop a virtual cybersecurity environment where these concepts can be studied and tested in a controlled laboratory.

## 3. Problem Statement

Many students learn cybersecurity concepts theoretically but have limited opportunities to understand how network reconnaissance, threat modeling, traffic analysis, security monitoring, and incident response work together in a practical environment.

The project addresses this gap by developing a virtual cybersecurity lab with separate attacker, defender, and target systems.

The environment will be used to study potential security threats, analyze network activity, monitor authentication events, and progressively implement security controls across four semesters.

## 4. Project Aim

To design and implement an end-to-end virtual cybersecurity lab for understanding network security, threat modeling, vulnerability assessment, security monitoring, and incident response.

## 5. Project Objectives

- Build a virtual cybersecurity environment using VirtualBox.
- Configure separate attacker, defender, and target systems.
- Establish network connectivity and document IP addressing.
- Perform authorized network reconnaissance and service discovery.
- Capture and analyze network traffic.
- Identify potential threats using the STRIDE methodology.
- Assess security risks and identify suitable controls.
- Develop basic Python-based security monitoring.
- Build a foundation for future VAPT, SOC, and incident response activities.

## 6. Project Scope

### Semester III – Foundation and Security Analysis

- Virtual lab setup and network architecture.
- Asset inventory and IP addressing.
- Network reconnaissance and attack-surface identification.
- Network traffic capture and baseline analysis.
- STRIDE threat modeling.
- Risk assessment and security control identification.
- Basic Python-based SSH authentication monitoring.
- Documentation and validation.

### Semester IV – Vulnerability Assessment and Penetration Testing

- Vulnerability identification and assessment.
- Authorized penetration testing.
- Analysis of security weaknesses.
- Documentation of findings and recommendations.

### Semester V – SOC and Incident Response

- Security event monitoring.
- Alert identification and triage.
- Investigation of suspicious activities.
- Incident response procedures.
- Basic digital forensic analysis.

### Semester VI – Remediation and Final Evaluation

- Security remediation and system hardening.
- Implementation of improved security controls.
- Retesting and validation.
- Final project integration and evaluation.

## 7. CIA Security Objectives

The project follows the three fundamental principles of information security.

### Confidentiality
Protect information and system access from unauthorized users.

### Integrity
Protect data, application information, and system configurations from unauthorized modification.

### Availability
Ensure that systems and services remain accessible to authorized users when required.

## 8. Lab Environment

The project uses three virtual machines:

| System | IP Address | Purpose |
|---|---|---|
| Kali Linux | 192.168.56.10 | Authorized security testing |
| Ubuntu Defender | 192.168.56.20 | Security monitoring and log analysis |
| Ubuntu Target | 192.168.56.30 | Target system hosting OWASP Juice Shop |

The virtual machines communicate through a VirtualBox Host-Only Network using the subnet 192.168.56.0/24. NAT adapters are also configured for internet connectivity.

## 9. Testing Boundaries

All security testing activities must remain within the authorized virtual laboratory.

Testing of public systems, college networks, organizational infrastructure, or third-party systems is outside the authorized project scope unless separate permission is obtained.

## 10. Expected Semester III Outcomes

- A functioning virtual cybersecurity lab.
- Documented network architecture and asset inventory.
- Verified network connectivity between lab systems.
- Reconnaissance and service discovery results.
- Initial network traffic baseline.
- STRIDE threat model.
- Risk assessment and security control documentation.
- Working Python SSH authentication monitoring script.
- Practical validation evidence and project documentation.

## 11. Conclusion

The project establishes a practical foundation for learning and implementing cybersecurity concepts through a controlled virtual environment.

Semester III focuses on infrastructure, reconnaissance, traffic analysis, threat modeling, risk assessment, and basic security monitoring. The subsequent semesters progressively extend this foundation into vulnerability assessment, SOC operations, incident response, remediation, and security validation.
