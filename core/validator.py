import ipaddress
import re

class IOCValidator:

    HASH_REGEX = r"\b[a-fA-F0-9]{32,64}\b"
    DOMAIN_REGEX = r"\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"
    URL_REGEX = r"https?://[^\s]+"

    @staticmethod
    def validate_ip(ip):
        try:
            ipaddress.ip_address(ip)
            return True
        except:
            return False