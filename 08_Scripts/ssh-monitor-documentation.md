# Python SSH Login Monitoring

## 1. Objective

The objective of this script is to monitor SSH authentication logs on the Ubuntu Defender VM and identify repeated failed login attempts.

## 2. Environment

- Operating System: Ubuntu Server 22.04.5
- Hostname: soc-defender
- Defender IP: 192.168.56.20
- Log File: /var/log/auth.log
- Programming Language: Python 3

## 3. Working Principle

The Python script continuously monitors the SSH authentication log file.

It performs the following operations:

1. Reads new entries added to /var/log/auth.log.
2. Checks whether an entry contains a failed password attempt.
3. Extracts the source IP address.
4. Counts failed login attempts separately for each IP address.
5. Displays a warning when an IP address reaches three failed attempts.

## 4. Detection Logic

The script uses:
- File handling to read authentication logs.
- Regular expressions to extract IP addresses.
- Dictionaries to maintain failed login counts.
- A continuous loop to monitor new log entries.
- Conditional statements to trigger a warning.

## 5. Validation and Test Results

The script was tested by generating three failed SSH login attempts from the Kali Attacker VM.

Source IP: 192.168.56.10

Observed output:

Failed login from: 192.168.56.10  
Total failures: 1

Failed login from: 192.168.56.10  
Total failures: 2

Failed login from: 192.168.56.10  
Total failures: 3

WARNING: Multiple failed SSH logins from 192.168.56.10

The warning was successfully generated after the third failed attempt.

## 6. Limitations

- The script monitors failed password entries only.
- The counter is maintained only while the script is running.
- It does not automatically block IP addresses.
- It does not provide a graphical dashboard or centralized SIEM functionality.

## 7. Conclusion

The Python SSH monitoring script successfully detected repeated failed SSH login attempts using authentication logs. This demonstrates a basic rule-based security monitoring approach and provides a foundation for future SOC and SIEM implementation.
