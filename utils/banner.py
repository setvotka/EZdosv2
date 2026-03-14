# utils/banner.py
from utils.colors import *

def show_banner():
    banner = f"""
{RED}╔═════════════════════════════╗
║  {CYAN}███████╗███████╗{RED}     ║
║  {CYAN}██╔════╝╚══███╔╝{RED}     ║
║  {CYAN}█████╗    ███╔╝ {RED}     ║
║  {CYAN}██╔══╝   ███╔╝ {RED}      ║
║  {CYAN}███████╗███████╗{RED}     ║
║  {CYAN}╚══════╝╚══════╝{RED}     ║
╠══════════════════════════════════╣
║  {WHITE}EZ DDoS v2{RED}          ║
║  {YELLOW}Author: votka.py{RED}   ║
╚══════════════════════════════════╝{RESET}
"""
    print(banner)