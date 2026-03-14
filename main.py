#!/usr/bin/env python3
import os
import sys
import time
from utils.banner import show_banner
from utils.colors import *
from config import Config
from modules import *

def main_menu():
    while True:
        os.system('clear' if os.name == 'posix' else 'cls')
        show_banner()
        print(f"{CYAN}╔════════════════════════════════════════╗")
        print(f"║         {WHITE}DDoS Toolkit Main Menu{CYAN}         ║")
        print(f"╠════════════════════════════════════════╣")
        print(f"║ {GREEN}[1]{CYAN} HTTP/HTTPS Flood                    ║")
        print(f"║ {GREEN}[2]{CYAN} UDP Flood                          ║")
        print(f"║ {GREEN}[3]{CYAN} TCP/SYN Flood                      ║")
        print(f"║ {GREEN}[4]{CYAN} Slowloris Attack                   ║")
        print(f"║ {GREEN}[5]{CYAN} DNS Amplification                  ║")
        print(f"║ {GREEN}[6]{CYAN} NTP Amplification                  ║")
        print(f"║ {GREEN}[7]{CYAN} Configure Target                   ║")
        print(f"║ {GREEN}[8]{CYAN} View Current Configuration          ║")
        print(f"║ {RED}[0]{CYAN} Exit                               ║")
        print(f"╚════════════════════════════════════════╝")
        
        choice = input(f"\n{YELLOW}Select option: {RESET}")
        
        if choice == '1':
            http_menu()
        elif choice == '2':
            udp_menu()
        elif choice == '3':
            tcp_menu()
        elif choice == '4':
            slowloris_menu()
        elif choice == '5':
            dns_menu()
        elif choice == '6':
            ntp_menu()
        elif choice == '7':
            configure_target()
        elif choice == '0':
            print(f"{GREEN}Exiting...{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}Invalid option!{RESET}")
            time.sleep(1)

def configure_target():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"{CYAN}╔════════════════════════════════════════╗")
    print(f"║         {WHITE}Target Configuration{CYAN}          ║")
    print(f"╚════════════════════════════════════════╝")
    
    ip = input(f"\n{YELLOW}Target IP: {RESET}")
    port = input(f"{YELLOW}Target Port (default 80): {RESET}") or "80"
    url = input(f"{YELLOW}Target URL (e.g., http://example.com): {RESET}")
    
    Config.set_target(ip, int(port), url)
    print(f"{GREEN}Target configured successfully!{RESET}")
    time.sleep(2)

def http_menu():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"{CYAN}╔════════════════════════════════════════╗")
    print(f"║         {WHITE}HTTP Flood Options{CYAN}           ║")
    print(f"╚════════════════════════════════════════╝")
    
    print(f"\n{GREEN}[1]{CYAN} GET Request Flood")
    print(f"{GREEN}[2]{CYAN} POST Request Flood")
    print(f"{GREEN}[3]{CYAN} Mixed Request Flood")
    print(f"{RED}[0]{CYAN} Back to Main Menu")
    
    choice = input(f"\n{YELLOW}Select HTTP attack type: {RESET}")
    
    if choice == '1':
        threads = int(input(f"{YELLOW}Number of threads (default 100): {RESET}") or "100")
        duration = int(input(f"{YELLOW}Duration in seconds (default 60): {RESET}") or "60")
        from modules.http_flood import http_get_flood
        http_get_flood(Config.target_ip, Config.target_port, threads, duration)
    elif choice == '2':
        threads = int(input(f"{YELLOW}Number of threads (default 100): {RESET}") or "100")
        duration = int(input(f"{YELLOW}Duration in seconds (default 60): {RESET}") or "60")
        from modules.http_flood import http_post_flood
        http_post_flood(Config.target_ip, Config.target_port, threads, duration)
    elif choice == '3':
        threads = int(input(f"{YELLOW}Number of threads (default 100): {RESET}") or "100")
        duration = int(input(f"{YELLOW}Duration in seconds (default 60): {RESET}") or "60")
        from modules.http_flood import http_mixed_flood
        http_mixed_flood(Config.target_ip, Config.target_port, threads, duration)
    elif choice == '0':
        return
    else:
        print(f"{RED}Invalid option!{RESET}")
        time.sleep(1)

# Similar menu functions for other attack types...
def udp_menu():
    # UDP flood menu implementation
    pass

def tcp_menu():
    # TCP flood menu implementation
    pass

def slowloris_menu():
    # Slowloris menu implementation
    pass

def dns_menu():
    # DNS amplification menu implementation
    pass

def ntp_menu():
    # NTP amplification menu implementation
    pass

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n{RED}Attack interrupted by user!{RESET}")
        sys.exit(0)