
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

## 6. Risk Assessment Method

A standalone risk-register file was not found during this repository audit. The risk register below is therefore added to this existing STRIDE document so the threats and their risk treatment remain together. The Semester III progress report states that a risk assessment and register were prepared, but the inspected repository path did not contain a separate risk-assessment file.

The ratings below are a **qualitative initial assessment** based on the lab architecture and the potential impacts already described in the STRIDE analysis. They are not measured probabilities, confirmed vulnerabilities, or results of successful exploitation.

### 6.1 Likelihood and Impact Scales

| Score | Likelihood | Impact |
|---:|---|---|
| 1 | Rare in the defined lab context | Negligible disruption or exposure |
| 2 | Unlikely, but plausible | Limited effect on one activity or asset |
| 3 | Possible under the lab's stated threat scenarios | Noticeable disruption, exposure, or loss of trust in evidence |
| 4 | Likely if relevant safeguards fail | Serious compromise of a key lab component or security information |
| 5 | Very likely in the stated context | Severe compromise of the lab environment or its core objectives |

**Risk score = Likelihood × Impact**

| Score range | Rating |
|---:|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

The score bands are a simple project-level prioritization method. They are not a formal organizational risk standard.

### 6.2 STRIDE Risk Register

| ID | STRIDE threat / affected asset | Initial likelihood | Initial impact | Initial score | Initial rating | Mitigation and treatment | Proposed risk owner | Residual likelihood | Residual impact | Residual score | Residual rating |
|---|---|---:|---:|---:|---|---|---|---:|---:|---:|---|
| R-01 | Spoofing: impersonation of an authorized SSH user on Ubuntu Defender | 3 | 4 | 12 | High | Apply strong authentication; restrict SSH access to authorized lab systems; use unique credentials; review failed and successful authentication events; disable compromised accounts and rotate credentials after suspected compromise. | Defender / Lab Administrator | 2 | 3 | 6 | Medium |
| R-02 | Tampering: unauthorized modification of application data or HTTP requests on Ubuntu Target | 3 | 4 | 12 | High | Enforce application access control and input validation; restrict write permissions; maintain known-good application configuration and backups; monitor application logs and relevant file changes; restore verified data and investigate unauthorized changes. | Target System / Application Administrator | 2 | 3 | 6 | Medium |
| R-03 | Repudiation: denial of an unauthorized login or system action | 2 | 3 | 6 | Medium | Retain authentication and audit logs; use consistent timestamps; restrict log modification and deletion; review relevant events; preserve log evidence during investigation. | Defender / Log Administrator | 1 | 2 | 2 | Low |
| R-04 | Information Disclosure: sensitive application information exposed through the Target web application | 3 | 4 | 12 | High | Restrict access to sensitive information; use encryption where applicable; avoid storing real personal or production data in the lab; review application access and security logs; revoke exposed credentials and restrict affected access. | Target System / Application Administrator | 2 | 3 | 6 | Medium |
| R-05 | Denial of Service: excessive requests affect availability of the Target web application | 3 | 4 | 12 | High | Keep testing within the authorized lab scope; apply request-rate and resource limits where supported; monitor traffic and service availability; stop abusive test traffic and restore the service if disrupted. | Lab / Network Administrator | 2 | 3 | 6 | Medium |
| R-06 | Elevation of Privilege: unauthorized acquisition of administrative privileges | 2 | 5 | 10 | High | Apply least privilege; restrict administrative accounts and sudo permissions; maintain secure file permissions and updates; monitor privilege changes and suspicious activity; remove unauthorized privileges and investigate the cause. | System Administrator | 2 | 4 | 8 | Medium |

**Owner note:** Owners are assigned by operational role because individual names were not specified in the project documentation. The project team should assign named owners if required by the submission format.

### 6.3 Risk Treatment and Residual Risk Notes

- **Initial risk** represents the assessed risk before relying on the listed mitigations.
- **Mitigation** records the existing STRIDE controls and practical strengthening actions relevant to this lab.
- **Residual risk** is a projected rating assuming the mitigations are correctly implemented and maintained. It has not been established through a completed retest of every threat.
- Residual risk must be reviewed after control validation, configuration changes, new findings, or an incident.
- Any High or Critical residual risk should be escalated to the project supervisor or responsible lab owner before the environment is used beyond the approved testing scope.

### 6.4 Risk Register Validation Status

The following validation activities are documented in Section 4. They provide supporting evidence for the lab's initial security analysis, but they do not prove that every STRIDE threat has been fully tested or mitigated.

| Related risk | Existing documented activity | What the activity supports | What remains unverified |
|---|---|---|---|
| R-01 Spoofing | SSH authentication events generated from Kali and monitored on Defender; Python script warns after three failed attempts | Demonstrates basic authentication-log monitoring | Successful spoofing prevention, credential strength, and full SSH hardening |
| R-02 Tampering | Nmap reconnaissance and HTTP/TCP traffic analysis | Identifies exposed services and provides traffic visibility | Application tampering prevention, integrity monitoring, and restoration testing |
| R-03 Repudiation | Authentication logs reviewed on Defender | Shows that authentication events are recorded and can be reviewed | Log integrity protection, retention, time synchronization, and audit completeness |
| R-04 Information Disclosure | Nmap service discovery and HTTP/TCP analysis | Provides limited visibility into exposed services and traffic | Comprehensive application data exposure assessment and encryption validation |
| R-05 Denial of Service | Initial traffic capture and service observations | Establishes limited normal-traffic observations | Controlled availability testing, rate-limit validation, and recovery testing |
| R-06 Elevation of Privilege | SSH monitoring and service discovery | Provides basic authentication and exposed-service visibility | Privilege-boundary testing, sudo review, and permission-hardening validation |

### 6.5 Review and Update Procedure

1. Reassess likelihood and impact when new lab findings or configuration changes are recorded.
2. Update the mitigation status only when the relevant control has been implemented.
3. Perform a safe, authorized validation test for each control and record its evidence.
4. Recalculate residual risk using the observed control effectiveness; do not treat the projected residual scores above as verified results.
5. Record the review date and reviewer when the project team performs the assessment.

