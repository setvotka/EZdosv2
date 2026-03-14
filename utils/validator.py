# utils/validator.py
import re
import socket
from utils.colors import *

class Validator:
    @staticmethod
    def validate_ip(ip):
        """Validate IPv4 address"""
        pattern = r'^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        if re.match(pattern, ip):
            return True
        print(f"{RED}[!] Invalid IP address format!{RESET}")
        return False
    
    @staticmethod
    def validate_port(port):
        """Validate port number"""
        try:
            port = int(port)
            if 1 <= port <= 65535:
                return True
            print(f"{RED}[!] Port must be between 1 and 65535!{RESET}")
            return False
        except ValueError:
            print(f"{RED}[!] Port must be a number!{RESET}")
            return False
    
    @staticmethod
    def validate_url(url):
        """Validate URL format"""
        pattern = r'^https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:\w*))?)?$'
        if re.match(pattern, url):
            return True
        print(f"{RED}[!] Invalid URL format! Use http:// or https://{RESET}")
        return False
    
    @staticmethod
    def validate_threads(threads):
        """Validate thread count"""
        try:
            threads = int(threads)
            if 1 <= threads <= 10000:
                return True
            print(f"{RED}[!] Threads must be between 1 and 10000!{RESET}")
            return False
        except ValueError:
            print(f"{RED}[!] Threads must be a number!{RESET}")
            return False
    
    @staticmethod
    def validate_duration(duration):
        """Validate attack duration"""
        try:
            duration = int(duration)
            if 1 <= duration <= 3600:
                return True
            print(f"{RED}[!] Duration must be between 1 and 3600 seconds!{RESET}")
            return False
        except ValueError:
            print(f"{RED}[!] Duration must be a number!{RESET}")
            return False
    
    @staticmethod
    def validate_packet_size(size):
        """Validate packet size"""
        try:
            size = int(size)
            if 1 <= size <= 65535:
                return True
            print(f"{RED}[!] Packet size must be between 1 and 65535 bytes!{RESET}")
            return False
        except ValueError:
            print(f"{RED}[!] Packet size must be a number!{RESET}")
            return False
    
    @staticmethod
    def validate_target(ip, port, url):
        """Validate complete target configuration"""
        if not Validator.validate_ip(ip):
            return False
        if not Validator.validate_port(port):
            return False
        if not Validator.validate_url(url):
            return False
        return True