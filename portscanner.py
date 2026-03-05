import socket
from IPy import IP


def check_ip(ip):
    try:
        IP(ip)
        return ip
    except ValueError:
        return socket.gethostbyname(ip)

def scan_port(ipaddress, port):
    try:
        sock = socket.socket()
        sock.settimeout(0.5)
        sock.connect((ipaddress, port))
        print('[+] Port ' + str(port) + ' is Open')
    except:
        print('[-] Port ' + str(port) + ' is Closed')


target = input('[+] Enter target to scan: ')
ipaddress = check_ip(target)


for port in range(75, 85):
    scan_port(ipaddress, port)