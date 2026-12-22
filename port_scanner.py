import socket

def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

host = input("Enter host to scan (e.g. localhost or an IP): ")
print("Scanning", host, "...")

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Alt"
}

for port, name in common_ports.items():
    if scan_port(host, port):
        print("Port", port, "(" + name + ") is OPEN")
    else:
        print("Port", port, "(" + name + ") is closed")
