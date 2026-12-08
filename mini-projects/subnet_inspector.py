"""Inspect an IPv4 subnet. Example: python subnet_inspector.py 192.168.1.42/27"""
import argparse
from ipaddress import IPv4Interface

def describe(address):
    net = address.network
    first = next(iter(net.hosts()))
    last = net.broadcast_address if net.prefixlen >= 31 else net.broadcast_address - 1
    return {
        "Network": net,
        "Mask": net.netmask,
        "Broadcast address": net.broadcast_address,
        "First host": first,
        "Last host": last,
        "Host count": int(last) - int(first) + 1,
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("address", type=IPv4Interface, help="IPv4 address/prefix")
    for label, value in describe(parser.parse_args().address).items():
        print(f"{label}: {value}")
