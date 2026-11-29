
# Network Traffic Analysis Using Wireshark

## 1. Introduction

Network traffic analysis is the process of capturing and examining data packets exchanged between devices on a network. It helps understand communication patterns, identify exposed services, and detect unusual network activity.

Wireshark was used to capture and analyze network traffic between the Kali Attacker VM and the Ubuntu Target VM.

## 2. Lab Environment

| Component | Configuration |
|---|---|
| Attacker | Kali Linux |
| Attacker IP | 192.168.56.10 |
| Target | Ubuntu Server |
| Target IP | 192.168.56.30 |
| Network | VirtualBox Host-Only |
| Subnet | 192.168.56.0/24 |
| Tool | Wireshark |

## 3. Traffic Capture

Network packets were captured on the Kali Linux host-only network interface using dumpcap and analyzed using Wireshark.

The capture contained:

- Total captured packets: 1,317
- Capture duration: Approximately 21 minutes
- Capture file format: PCAPNG
- Interface: Host-only network interface

The capture included network communication generated during lab connectivity and web application testing.

## 4. ICMP Traffic Analysis

Display filter used:

`icmp`

The analysis displayed 8 ICMP packets involving the Target VM.

Observations:

- ICMP Echo Request packets were sent from Kali Linux to the Target VM.
- ICMP Echo Reply packets were received from the Target VM.
- The successful request and reply exchange confirmed network reachability between the two machines.

## 5. HTTP and TCP Traffic Analysis

Display filter used:

`tcp.port == 80`

The analysis displayed 10 packets involving the Target VM on TCP port 80.

Observations:

- TCP connection establishment was observed through the handshake.
- An HTTP HEAD request was sent to the Target web application.
- The Target returned an HTTP 200 OK response.
- TCP connection termination packets were also observed.

This confirmed that the web application was reachable over HTTP.

## 6. Key Findings

1. The Kali Attacker VM and Ubuntu Target VM successfully communicated over the host-only network.
2. ICMP traffic confirmed network connectivity.
3. TCP traffic showed communication over port 80.
4. The HTTP 200 OK response confirmed that the Target web application was accessible.
5. Wireshark provided visibility into the packet-level communication between the lab machines.

## 7. Conclusion

Wireshark was successfully used to capture and analyze network traffic in the cybersecurity lab. The analysis established a basic understanding of ICMP communication, TCP connections, and HTTP requests and responses.

This traffic baseline provides a reference for comparing network behavior during future vulnerability assessment and security testing activities.
