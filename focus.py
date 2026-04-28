import sys
import time
import os

HOSTS_FILE = "/etc/hosts"
REDIRECT = "127.0.0.1"
SITES = ["www.reddit.com", "twitter.com", "news.ycombinator.com"]

def start_focus(duration_mins):
    print(f"[*] Activating FOCUS MODE for {duration_mins} minutes...")
    print(f"[*] Blocking: {', '.join(SITES)}")
    # Simulated execution
    print(f"[!] Root privileges required to write to {HOSTS_FILE}")
    print("[*] Timer started. Focus.")
    
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: sudo python focus.py <minutes>")
        sys.exit(1)
    start_focus(int(sys.argv[1]))
