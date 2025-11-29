# Cyber Recon Suite

A Python-based ethical hacking toolkit developed after completing the Cisco Ethical Hacker course. This project demonstrates reconnaissance, port scanning, service fingerprinting, and weak service detection in a safe, educational environment.

---

## 🔧 Features
- Host discovery using ICMP (ping sweep)  
- Multi-threaded scanning of common high-risk ports  
- Service banner grabbing and version detection  
- Detection of weak or outdated services  
- Basic TLS certificate inspection for HTTPS hosts  

---

## 📂 Technologies Used
- Python 3  
- socket, threading, ssl, subprocess modules  

---

## 🚀 How to Run

### Recon Scanner
```bash
python3 recon_scanner.py
Input: Target IP address

Service Analyzer
bash
Copy code
python3 service_analyzer.py
Input: Target IP address

⚠️ Disclaimer
This project is for educational and authorized testing only. Do NOT scan networks or systems without explicit permission. Unauthorized testing is illegal.