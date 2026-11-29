
# STRIDE Threat Modeling

## 1. Introduction

STRIDE is a threat modeling framework used to identify potential security threats in an information system. It helps evaluate risks that may affect the confidentiality, integrity, and availability of a system.

This analysis focuses on the three virtual machines configured in our Semester III cybersecurity lab.

## 2. STRIDE Threat Analysis

| Category | Potential Threat | Possible Impact |
|---|---|---|
| Spoofing | An attacker attempts to impersonate an authorized SSH user on the Defender VM. | Unauthorized access to the system. |
| Tampering | An attacker modifies application data or HTTP requests on the Target VM. | Loss of data integrity. |
| Repudiation | A user denies performing an unauthorized login or system action. | Reduced accountability and difficulty investigating incidents. |
| Information Disclosure | Sensitive application information is exposed through the Target web application. | Loss of confidentiality. |
| Denial of Service | Excessive requests affect the availability of the Target web application. | Service disruption. |
| Elevation of Privilege | An attacker attempts to gain administrative privileges without authorization. | Unauthorized control over system resources. |

## 3. Security Controls

| Category | Preventive Controls | Detective Controls | Corrective Controls |
|---|---|---|---|
| Spoofing | Strong authentication and access restrictions. | Monitor SSH authentication logs. | Disable compromised accounts and reset credentials. |
| Tampering | Input validation and access control. | Monitor application logs and file changes. | Restore modified data and investigate the incident. |
| Repudiation | Maintain authentication logs and audit records. | Review system logs and user activity. | Investigate incidents using recorded evidence. |
| Information Disclosure | Encryption and restricted access to sensitive information. | Monitor unusual access and application activity. | Revoke exposed credentials and restrict access. |
| Denial of Service | Rate limiting and resource restrictions. | Monitor network traffic and service availability. | Block abusive traffic and restore services. |
| Elevation of Privilege | Least privilege and secure permissions. | Monitor privilege changes and suspicious activity. | Remove unauthorized privileges and investigate the incident. |

## 4. Validation Activities in Our Lab

The following activities were performed as part of the initial security analysis:

- SSH authentication events were generated from the Kali Attacker VM.
- Authentication logs were monitored on the Ubuntu Defender VM.
- A Python monitoring script detected repeated failed SSH login attempts and generated a warning after three failures.
- Nmap was used to identify exposed services on the Target VM.
- Wireshark was used to analyze ICMP and HTTP/TCP network traffic.

These activities demonstrate basic reconnaissance, traffic analysis, and security monitoring. They do not indicate that all identified threats were successfully exploited or fully mitigated.

## 5. Conclusion

The STRIDE framework helped identify potential security threats affecting the cybersecurity lab environment. The identified threats and suggested controls provide a foundation for future vulnerability assessment, security monitoring, incident response, and remediation activities.
