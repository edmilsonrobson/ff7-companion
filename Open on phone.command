#!/usr/bin/python3
"""Serve only the guide on this Mac's private network, until Control-C."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from ipaddress import ip_address, ip_network
from pathlib import Path
from subprocess import run

page = Path(__file__).resolve().with_name('index.html').read_bytes()
private = [ip_network(cidr) for cidr in ('10.0.0.0/8','172.16.0.0/12','192.168.0.0/16')]
def private_ip(address):
    return any(ip_address(address) in net for net in private)

class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        if not private_ip(self.client_address[0]) or self.path != '/':
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(page)))
        self.send_header('Cache-Control','no-cache')
        self.end_headers()
        self.wfile.write(page)
    def log_message(self, *args):
        pass

if __name__ == '__main__':
    for device in ['en0','en1','en2','en3','en4','en5','en6','en7','en8','en9']:
        address = run(['/usr/sbin/ipconfig','getifaddr',device],capture_output=True,text=True).stdout.strip()
        if address and private_ip(address):
            break
    else:
        raise SystemExit('Connect your Mac to your private Wi-Fi and try again.')
    with ThreadingHTTPServer((address, 7747), Page) as server:
        print(f'On the same Wi-Fi, open http://{address}:7747/ on your phone.')
        print('Only the guide is shared. Press Control-C to stop sharing.')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
