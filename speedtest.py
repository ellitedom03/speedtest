#!/usr/bin/env python3
"""SpeedTest — Quick internet speed test. HamdenTwins Digital. MIT."""
import sys, time, urllib.request, argparse
V="1.0.0"
def main():
    p = argparse.ArgumentParser(description=f"SpeedTest v{V}")
    a = p.parse_args()
    urls = ["http://speedtest.tele2.net/1MB.zip","http://speedtest.tele2.net/100KB.zip"]
    for url in urls:
        try:
            start = time.time()
            data = urllib.request.urlopen(url, timeout=15).read()
            elapsed = time.time() - start
            speed = len(data) * 8 / elapsed / 1_000_000
            print(f"  {len(data)//1024}KB: {speed:.1f} Mbps ({elapsed:.2f}s)")
        except Exception as e: print(f"  Error: {e}")
