# Semester III – Practical Evidence Index

## 1. Objective

This document organizes the screenshots collected during the implementation and testing of the End-to-End Cyber Defense Lab.

## 2. Evidence List

| Evidence ID | Screenshot Filename | Description |
|---|---|---|
| SS01 | SS01_HTTP_Response_Target_JuiceShop.png | HTTP 200 OK response from the target web application |
| SS02 | SS02_Wireshark_ICMP_Traffic_Analysis.png | ICMP Echo Requests and Replies in Wireshark |
| SS03 | SS03_Wireshark_HTTP_TCP_Analysis.png | HTTP and TCP communication analysis |
| SS04 | SS04_Python_SSH_Login_Monitoring.png | Python script detecting repeated failed SSH logins |
| SS05 | SS05_Kali_Failed_SSH_Login_Attempts.png | Failed SSH login attempts generated from Kali |
| SS06 | SS06_Defender_SSH_Authentication_Logs.png | Failed SSH authentication events in Defender logs |
| SS07 | SS07_VirtualBox_Three_VMs.png | Three virtual machines configured in VirtualBox |
| SS08 | SS08_IP_Addressing_All_VMs.png | IP address configuration of all three virtual machines |
| SS09 | SS09_Network_Connectivity_Ping.png | Network connectivity testing between virtual machines |
| SS10 | SS10_Nmap_Target_Scan.png | Nmap service discovery results |
| SS11 | SS11_Live_SSH_Authentication_Monitoring.png | Live SSH authentication event in Defender logs |

## 3. Evidence Categories

### Virtual Lab Setup
- Virtual machine configuration
- IP addressing
- Network connectivity

### Reconnaissance
- Nmap service discovery
- HTTP response verification

### Traffic Analysis
- ICMP packet analysis
- HTTP/TCP packet analysis

### Security Monitoring
- Failed SSH login attempts
- Defender authentication logs
- Python monitoring alerts
- Live SSH authentication monitoring

## 4. Conclusion

The collected screenshots provide practical evidence of the Semester III implementation and validation activities.

## 5. Semester III Validation Test Matrix

This matrix consolidates the validation activities described in the README, Semester III progress report, and existing evidence index. The actual-result statements below are limited to results explicitly documented in those project records. A listed screenshot filename is the repository's evidence reference; its physical presence and image contents should be checked before final submission.

**Status meaning**
- **PASS (documented):** The project documentation explicitly reports that the activity was performed successfully.
- **NOT TESTED / NOT VERIFIED:** The available project records do not establish the result. Do not report these as passed without additional evidence.

| Test ID | Objective | Expected Result | Actual Result (documented) | Status | Evidence Filename |
|---|---|---|---|---|---|
| VAL-01 | Verify that the three lab VMs are configured in VirtualBox | Kali Attacker, Ubuntu Defender, and Ubuntu Target are configured | The README and progress report state that all three VMs were created and configured | PASS (documented) | SS07_VirtualBox_Three_VMs.png |
| VAL-02 | Verify host-only IP addressing | Each VM has its documented host-only IP address | The project records Kali 192.168.56.10, Defender 192.168.56.20, and Target 192.168.56.30 | PASS (documented) | SS08_IP_Addressing_All_VMs.png |
| VAL-03 | Verify network connectivity between lab VMs | Intended lab systems respond to the documented connectivity checks | The progress report states that VM communication was verified using ping | PASS (documented) | SS09_Network_Connectivity_Ping.png |
| VAL-04 | Verify SSH connectivity to Ubuntu systems | SSH connection can be established to the intended Ubuntu system using authorized credentials | The progress report states that SSH connectivity was tested; a specific successful-session output is not described in the evidence index | PASS (documented; screenshot detail to verify) | No dedicated SSH-success screenshot is listed in the current evidence index |
| VAL-05 | Discover target services using Nmap | Nmap identifies services exposed by the target within the lab | README and progress report state that SSH (22) and HTTP (80) were identified | PASS (documented) | SS10_Nmap_Target_Scan.png |
| VAL-06 | Verify HTTP access to OWASP Juice Shop | The target web application responds to an HTTP request | Evidence index describes an HTTP 200 OK response from the target application | PASS (documented) | SS01_HTTP_Response_Target_JuiceShop.png |
| VAL-07 | Analyze ICMP traffic in Wireshark | ICMP Echo Requests and Replies are visible for lab communication | Evidence index describes ICMP Echo Requests and Replies; progress report confirms ICMP analysis | PASS (documented) | SS02_Wireshark_ICMP_Traffic_Analysis.png |
| VAL-08 | Analyze HTTP/TCP traffic in Wireshark | HTTP/TCP communication can be observed and analyzed | Evidence index describes HTTP and TCP communication analysis; progress report confirms the analysis | PASS (documented) | SS03_Wireshark_HTTP_TCP_Analysis.png |
| VAL-09 | Generate failed SSH authentication attempts from Kali | Failed login events are generated against the Defender VM | Evidence index identifies a screenshot of failed SSH attempts generated from Kali; README reports that three incorrect attempts were generated | PASS (documented) | SS05_Kali_Failed_SSH_Login_Attempts.png |
| VAL-10 | Verify failed SSH events in Defender authentication logs | Failed authentication events are recorded in Defender logs | README and progress report state that the events were verified in Defender authentication logs | PASS (documented) | SS06_Defender_SSH_Authentication_Logs.png |
| VAL-11 | Validate Python SSH monitoring alert threshold | The monitoring script detects three failed attempts and displays a warning | README explicitly states that all three failed attempts were detected and the expected warning was generated | PASS (documented) | SS04_Python_SSH_Login_Monitoring.png |
| VAL-12 | Verify live SSH authentication monitoring | A live authentication event is visible in Defender monitoring/log output | Evidence index describes a live SSH authentication event in Defender logs; a detailed test outcome is not stated elsewhere in the inspected text | NOT VERIFIED (evidence description only) | SS11_Live_SSH_Authentication_Monitoring.png |

### 5.1 Validation Scope and Limitations

- The PASS statuses mean the activity is reported as completed in the project documentation. They are not an independent re-execution of the test in the current lab.
- The evidence index lists the filenames above, but this audit did not independently verify that each image file is present in the repository or that its contents match its description.
- VAL-04 is supported by the progress report's statement that SSH connectivity was tested, but the current evidence index does not list a dedicated successful SSH-session screenshot.
- VAL-12 is marked NOT VERIFIED because the evidence index describes the screenshot but the inspected project text does not state a specific live-monitoring test outcome.
- This matrix does not claim that all STRIDE threats have been exploited, all security controls have been validated, or the environment is production-secure.
- Future tests such as privilege-boundary validation, application tampering prevention, log integrity, rate limiting, and recovery should be recorded when they are actually performed.

### 5.2 Evidence Verification Before Submission

Before final submission, the project team should:
1. Confirm that each referenced screenshot exists at the listed path in the repository.
2. Open each screenshot and verify that it visibly supports the corresponding test.
3. Add a successful SSH-session screenshot if available, or keep VAL-04's evidence limitation explicit.
4. Perform and document the live monitoring check before changing VAL-12 from NOT VERIFIED.
5. Record the test date, tester, environment, and any deviations if the institution requires formal test records.

