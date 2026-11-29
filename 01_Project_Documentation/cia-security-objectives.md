# CIA Triad – Security Objectives

## 1. Introduction

The CIA Triad represents three fundamental principles of information security: Confidentiality, Integrity, and Availability.

These principles guide the security objectives of the End-to-End Cyber Defense Lab.

## 2. Confidentiality

Confidentiality ensures that information is accessible only to authorized users.

### Security Objectives
- Prevent unauthorized access to systems and data.
- Protect SSH credentials and authentication information.
- Restrict access to sensitive application information.
- Apply authentication and access control mechanisms.

### Implementation in Our Lab
- SSH authentication is used to control remote access.
- Authentication logs are monitored for suspicious login attempts.
- Network services are identified to understand potential exposure.

## 3. Integrity

Integrity ensures that information remains accurate, complete, and protected from unauthorized modification.

### Security Objectives
- Prevent unauthorized modification of files and application data.
- Maintain trustworthy system configurations.
- Identify suspicious changes to systems and services.
- Maintain reliable records of security events.

### Implementation in Our Lab
- System and authentication logs provide records of security activity.
- Threat modeling identifies possible data tampering scenarios.
- Risk assessment identifies potential integrity-related risks.

## 4. Availability

Availability ensures that systems and services remain accessible to authorized users when required.

### Security Objectives
- Maintain access to essential services.
- Identify service disruptions and unusual traffic.
- Reduce the impact of denial-of-service threats.
- Maintain recovery options for affected systems.

### Implementation in Our Lab
- Network connectivity is tested between virtual machines.
- The target web application is checked for HTTP availability.
- Risk assessment considers possible service disruption.
- Virtual machine snapshots can support recovery from configuration problems.

## 5. CIA Security Objective Summary

| Principle | Main Goal | Example Threat |
|---|---|---|
| Confidentiality | Protect information from unauthorized access | Information disclosure |
| Integrity | Prevent unauthorized data modification | Data tampering |
| Availability | Keep services accessible | Denial of Service |

## 6. Conclusion

The CIA Triad provides the foundation for defining the security objectives of the cybersecurity lab. Confidentiality protects information, Integrity protects its accuracy, and Availability ensures that systems remain accessible. These objectives guide the selection of security controls and the evaluation of potential threats.
