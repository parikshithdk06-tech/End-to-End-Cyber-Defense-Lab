# Wireshark Traffic Analysis and Network Baseline

## 1. Objective

The objective of this activity was to capture and analyze network traffic between the Kali Linux attacker VM and the Ubuntu target VM. Wireshark was used to observe ICMP and HTTP/TCP communication and establish a basic network traffic baseline.

## 2. Lab Environment

| Component | Details |
|---|---|
| Attacker VM | Kali Linux |
| Attacker IP | 192.168.56.10 |
| Target VM | Ubuntu Server |
| Target IP | 192.168.56.30 |
| Network | VirtualBox Host-Only |
| Network Range | 192.168.56.0/24 |
| Tools | Wireshark, dumpcap, tshark |

## 3. Traffic Capture

Network packets were captured on the Kali host-only network interface using dumpcap.

The capture was saved in PCAPNG format and analyzed using Wireshark and tshark.

**Capture observations:**
- Total captured packets: 1,317
- Capture duration: Approximately 21 minutes
- Capture file size: Approximately 161 KB
- Packet drops reported: 0

The capture includes network activity during the observation period and is not limited exclusively to the test traffic generated for this project.

## 4. ICMP Traffic Analysis

**Display Filter:** `icmp`

The ICMP filter displayed 8 packets involving the target IP address.

Observed packets included:
- ICMP Echo Requests sent from Kali to the target.
- ICMP Echo Replies received from the target.

This confirmed that the two virtual machines could communicate over the host-only network.

## 5. HTTP and TCP Traffic Analysis

**Display Filter:** `tcp.port == 80`

The filter displayed 10 packets involving TCP port 80 on the target.

Observed communication included:
- TCP connection establishment.
- HTTP HEAD request from Kali.
- HTTP 200 OK response from the target.
- TCP connection termination.

This confirmed that the target web application was reachable over HTTP.

## 6. Baseline Observations

The following observations were established:

1. ICMP traffic was observed during connectivity testing.
2. TCP traffic was observed between Kali and the target on port 80.
3. The target responded successfully to an HTTP request.
4. SSH communication was separately verified on port 22.

These observations provide a basic reference for normal lab communication. More extensive traffic collection would be required to establish a reliable long-term baseline.

## 7. Security Relevance

Traffic analysis helps identify:
- Unexpected communication between systems.
- Unusual connection attempts.
- Unexpectedly exposed services.
- Abnormal traffic patterns that may require investigation.

In later project semesters, this baseline can be compared with suspicious traffic generated during authorized security testing.

## 8. Conclusion

Wireshark and command-line packet analysis tools were used to capture and inspect network traffic in the virtual cybersecurity lab. ICMP and HTTP/TCP communication were successfully observed, providing an initial network traffic baseline for future security monitoring and investigation.
