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

## 8. Final Semester III Submission Readiness Checklist

Use this checklist immediately before submission. A checked item means the project documentation records the activity; items requiring fresh visual or practical verification remain unchecked.

### A. Technical deliverables
- [x] Three-VM VirtualBox lab documented: Kali Attacker, Ubuntu Defender, Ubuntu Target.
- [x] Host-Only network and NAT configuration documented.
- [x] IP addressing and communication paths documented.
- [x] Nmap reconnaissance and identified SSH/HTTP services documented.
- [x] OWASP Juice Shop target access documented.
- [x] dumpcap/Wireshark traffic capture and ICMP/HTTP-TCP analysis documented.
- [x] Initial traffic baseline documented.
- [x] STRIDE threats and preventive, detective, corrective controls documented.
- [x] CIA and asset criticality classification added to the existing asset inventory.
- [x] Qualitative likelihood/impact risk register added; residual ratings labelled as projected.
- [x] Python SSH failed-login monitoring and three-attempt warning documented.
- [x] Validation matrix added to the evidence index.

### B. Evidence and accuracy checks
- [x] All 11 expected evidence IDs were found in the GitHub evidence directory.
- [ ] Open each of the 11 screenshots and confirm that its visible contents support the evidence description.
- [ ] Correct SS01–SS06 duplicate .png extensions after confirming file identity.
- [ ] Inspect SS08 image signature before deciding whether its correct extension is .png or .jpg.
- [ ] Recheck evidence links after any rename.
- [ ] If required by the evaluator, re-run the practical tests and record fresh test date, tester, actual result, and evidence.
- [ ] Revalidate security controls before describing residual risk as verified.

### C. Presentation and demonstration
- [ ] Prepare and review final slides.
- [ ] Rehearse the practical demonstration from a clean VM startup.
- [ ] Confirm Kali, Defender, Target, Juice Shop, and network connectivity work on demonstration day.
- [ ] Keep a fallback set of verified screenshots in case a VM or network service fails.
- [ ] Prepare answers to the technical viva questions in Section 10.

### D. Scope and claims
- [x] Keep the Semester III scope limited to lab setup, reconnaissance, traffic analysis, threat modeling, risk assessment, and basic SSH monitoring.
- [x] Label the campus/enterprise network diagram as a proposed design, not an implemented environment.
- [x] Keep centralized SIEM, IDS deployment, advanced VAPT, incident response, remediation, and system hardening as future-semester work unless separately implemented and evidenced.

## 9. Practical Demonstration Sequence

The following sequence is a presentation plan based on the documented lab. Run commands only against the project's authorized virtual machines. Use the actual interface names and service configuration shown by the running VMs; do not assume an interface name.

| Step | Demonstration | Suggested action / command | What to explain |
|---:|---|---|---|
| 1 | Introduce the lab | Show VirtualBox Manager | Kali is the authorized testing VM, Ubuntu is the Defender, and the second Ubuntu VM is the Target. |
| 2 | Show network configuration | Show each VM's Host-Only and NAT adapter settings | Host-Only supports private lab communication; NAT provides internet access. |
| 3 | Verify IP addresses | On each Linux VM: `ip addr` | Match the Host-Only addresses with the documented 192.168.56.0/24 plan. |
| 4 | Verify connectivity | From Kali: `ping -c 4 192.168.56.20` and `ping -c 4 192.168.56.30` | Explain ICMP reachability between the lab systems. |
| 5 | Show target web application | Open `http://192.168.56.30` in the Kali browser, if the service is running | Identify OWASP Juice Shop as the deliberately vulnerable practice target. |
| 6 | Show reconnaissance | From Kali: `nmap -sV 192.168.56.30` | Explain service discovery and the documented SSH/HTTP exposure. |
| 7 | Show traffic capture | Open the existing capture in Wireshark or start a capture on the correct lab interface | Show ICMP and HTTP/TCP observations; explain the initial baseline's limits. |
| 8 | Show Defender logs | On Defender: `sudo tail -n 30 /var/log/auth.log` | Explain where authentication events are recorded. |
| 9 | Demonstrate failed-login monitoring | Show the Python monitoring script and, if time permits, generate three controlled failed SSH attempts from Kali | Explain source-IP counting and the warning threshold. Do not use real user credentials. |
| 10 | Show detection result | Return to Defender terminal and show the warning and matching log events | Connect the observed event to the detective control and validation matrix. |
| 11 | Explain risk and controls | Show STRIDE and risk-register tables | Explain likelihood × impact, treatment, and why residual risk is still projected. |
| 12 | Close with scope and roadmap | Show the four-semester roadmap | Explain what is implemented now and what is planned for later semesters. |

**Demo safety and fallback:** Keep the demonstration inside the Host-Only lab and the explicitly authorized Juice Shop target. Do not run destructive tests or uncontrolled denial-of-service activity. If a live VM step fails, explain the issue honestly and use only a screenshot whose contents you have personally verified.

## 10. Teacher Presentation Structure

Suggested 8-slide structure; adapt to the teacher's required slide count.

1. **Title and team** – Project title, team members, course/semester, and one-sentence purpose.
2. **Problem and objectives** – Why a controlled cyber defense lab is useful; list the Semester III objectives.
3. **Implemented lab architecture** – Three VMs, roles, IP addresses, VirtualBox, Host-Only and NAT.
4. **Reconnaissance and attack surface** – Nmap service discovery, SSH/HTTP, and Juice Shop access.
5. **Traffic analysis** – dumpcap/Wireshark, ICMP and HTTP/TCP observations, and the initial-baseline limitation.
6. **Threat modeling and risk assessment** – STRIDE, CIA/asset classification, risk scoring and controls.
7. **Security monitoring and validation** – Python SSH monitor, three-failed-attempt warning, Defender logs, and evidence matrix.
8. **Conclusion and future roadmap** – What Semester III established, remaining evidence checks, and Semesters IV–VI.

**Presentation wording:** Describe the three-VM lab as implemented. Describe the campus/enterprise VLAN and SOC architecture as a proposed design only. Describe future SIEM, IDS, incident response, advanced VAPT, remediation, and hardening as planned work, not completed features.

## 11. Technical Viva Preparation

Use these as concise model-answer prompts. Explain with your own observed lab results during the viva.

1. **What is the purpose of this project?**  
   To build a controlled virtual environment for learning network reconnaissance, traffic analysis, threat identification, and basic defensive monitoring.

2. **Why did you use three virtual machines?**  
   To separate the authorized testing role, defensive monitoring role, and target application role.

3. **What is the difference between Host-Only and NAT networking?**  
   Host-Only provides private communication between the host and lab VMs; NAT provides outbound network access through the host's network connection.

4. **What does the 192.168.56.0/24 network represent?**  
   It is the documented private Host-Only subnet used by the lab.

5. **What is Nmap used for?**  
   Network discovery and identification of open ports and services on an authorized target.

6. **What did the documented Nmap scan identify?**  
   SSH on port 22 and HTTP on port 80 on the target, according to the project records.

7. **What is the purpose of OWASP Juice Shop?**  
   It is an intentionally vulnerable web application used as a controlled target for security learning and testing.

8. **Why use Wireshark?**  
   To capture and inspect network packets and understand communication such as ICMP and HTTP/TCP.

9. **What is the difference between ICMP and TCP?**  
   ICMP supports network diagnostic and error messaging; TCP provides connection-oriented transport for application data.

10. **What is a traffic baseline?**  
    An initial record of observed network behavior that can be used as a comparison point; the current lab baseline is limited and not a long-term profile.

11. **What does STRIDE stand for?**  
    Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege.

12. **What is the CIA triad?**  
    Confidentiality, Integrity, and Availability—the three core information-security objectives used in the asset assessment.

13. **How is the initial risk score calculated in this project?**  
    Likelihood multiplied by impact, each rated from 1 to 5 using the project's qualitative scale.

14. **What is residual risk?**  
    Risk remaining after controls are applied. In this report the residual scores are projected and still require control validation.

15. **What does the Python monitoring script do?**  
    It monitors Ubuntu authentication logs, counts failed SSH attempts by source IP, and displays a warning at three failed attempts.

16. **Where are the authentication events read from?**  
    The documented script monitors `/var/log/auth.log` on the Ubuntu Defender.

17. **Is the monitoring script a full SIEM?**  
    No. It is a basic log-monitoring script; centralized SIEM collection, correlation, dashboards, and incident workflows are future work.

18. **What is the difference between preventive, detective, and corrective controls?**  
    Preventive controls try to stop an event; detective controls identify it; corrective controls help restore or remediate after it occurs.

19. **Is the proposed campus/enterprise diagram deployed?**  
    No. It is a proposed reference architecture. The implemented environment is the three-VM VirtualBox lab.

20. **What are the limitations and next steps?**  
    Screenshot contents need visual verification, seven filenames need careful cleanup, residual risks need retesting, and later semesters will address advanced VAPT, SOC/incident response, remediation, and hardening.

