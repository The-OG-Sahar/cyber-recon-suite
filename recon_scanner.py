import socket

KNOWN_WEAK = [
    "OpenSSH_5", 
    "vsFTPd 2.3.4",
    "Apache/2.2",
    "Microsoft-IIS/6.0"
]

def grab_banner(ip, port):
    try:
        sock = socket.socket()
        sock.settimeout(1.5)
        sock.connect((ip, port))
        banner = sock.recv(2048).decode(errors="ignore").strip()
        sock.close()
        return banner
    except:
        return None

def analyze_banner(port, banner):
    weak = False
    for sig in KNOWN_WEAK:
        if sig in banner:
            weak = True

    if weak:
        print(f"[!] Weak service detected on {port}: {banner}")
    else:
        print(f"[+] {port} service: {banner}")

def main():
    print("=== Service Analyzer ===")
    ip = input("Target IP: ")

    ports = [21, 22, 23, 25, 80, 110, 443]

    for p in ports:
        banner = grab_banner(ip, p)
        if banner:
            analyze_banner(p, banner)

if __name__ == "__main__":
    main()
