import socket 
import request
import argsparse
import sys

FIREWALLS = {

    "WAF": [
        "Cloudflare WAF",
        "Akamai App & API Protector",
        "Imperva WAF",
        "AWS WAF",
        "Azure WAF",
        "Google Cloud Armor",
        "F5 Advanced WAF",
        "Fortinet FortiWeb",
        "Barracuda WAF",
        "Sucuri Website Firewall",
        "Fastly Next-Gen WAF",
        "Radware Cloud WAF",
        "Check Point CloudGuard WAF",
        "NetScaler WAF",
        "Oracle Cloud WAF",
        "Alibaba Cloud WAF",
        "Wallarm WAF",
        "Gcore WAF",
        "Bunny Shield",
        "Azion WAF",
        "Reblaze WAF",
        "Myra WAF",
        "AppTrana",
        "NSFOCUS WAF",
        "open-appsec",
        "ModSecurity",
        "Coraza WAF",
        "NGINX App Protect",
        "BunkerWeb",
        "SafeLine WAF",
        "Tencent Cloud WAF",
        "Huawei Cloud WAF",
        "Baidu Cloud WAF",
        "Prophaze WAF",
        "ThreatX WAF",
        "Wordfence WAF",
        "Patchstack",
        "NinjaFirewall",
        "MalCare WAF",
        "SiteLock TrueShield",
        "BitNinja WAF",
        "LiteSpeed WAF",
        "NAXSI",
        "Tempesta FW"
    ],

    "NETWORK": [
        "Fortinet FortiGate",
        "Palo Alto Networks",
        "Cisco Secure Firewall",
        "Cisco Firepower",
        "Check Point Quantum",
        "Sophos Firewall",
        "Juniper SRX",
        "SonicWall",
        "WatchGuard Firebox",
        "Huawei USG",
        "Hillstone Networks",
        "Stormshield",
        "Forcepoint NGFW",
        "Barracuda CloudGen",
        "Zyxel ATP",
        "Zyxel USG FLEX",
        "pfSense",
        "OPNsense",
        "MikroTik RouterOS",
        "Ubiquiti UniFi Gateway",
        "Sangfor NGAF",
        "AhnLab TrusGuard",
        "GajShield",
        "Radware DefensePro",
        "A10 Thunder",
        "Array Networks"
    ],

    "HOST": [
        "Windows Defender Firewall",
        "iptables",
        "nftables",
        "firewalld",
        "UFW",
        "Shorewall",
        "ferm",
        "OpenSnitch",
        "CSF",
        "PF (Packet Filter)",
        "IPFW",
        "IPFilter",
        "macOS Application Firewall",
        "Solaris IP Filter"
    ],

    "OPEN_SOURCE": [
        "pfSense CE",
        "OPNsense",
        "IPFire",
        "OpenWrt Firewall4",
        "VyOS Firewall",
        "Endian Firewall",
        "NethSecurity",
        "ClearOS",
        "Smoothwall",
        "DynFi Firewall",
        "Linux nftables",
        "Linux iptables"
    ],

    "CLOUD": [
        "AWS Network Firewall",
        "AWS WAF",
        "Azure Firewall",
        "Azure WAF",
        "Google Cloud Armor",
        "Google VPC Firewall",
        "Oracle OCI Network Firewall",
        "Alibaba Cloud Firewall",
        "Huawei Cloud Firewall",
        "Tencent Cloud Firewall",
        "IBM Cloud Network Firewall",
        "Cloudflare Magic Firewall",
        "Cloudflare WAF",
        "DigitalOcean Cloud Firewalls",
        "Vultr Firewall",
        "OVHcloud Network Firewall",
        "Hetzner Cloud Firewall"
    ],

    "SEGMENTATION": [
        "Illumio Core",
        "Akamai Guardicore",
        "VMware NSX Distributed Firewall",
        "Cisco Secure Workload",
        "ColorTokens Xshield",
        "Zscaler Cloud Firewall",
        "Cato Cloud Firewall",
        "Netskope Security Gateway",
        "Versa Secure SD-WAN"
    ]
}


def list_firewalls():

    total = 0

    for category, products in FIREWALLS.items():

        print(f"\n=== {category} ===")

        for firewall in products:
            print(f"  [+] {firewall}")
            total += 1

    print(f"\nTotal de entradas: {total}")


if __name__ == "__main__":
    list_firewalls()
