import re
from core.validator import IOCValidator

class IOCParser:

    def parse(self, data):

        iocs = {
            "ip": set(),
            "domain": set(),
            "url": set(),
            "hash": set(),
            "email": set()
        }

        ip_regex = r"\b\d{1,3}(?:\.\d{1,3}){3}\b"

        for ip in re.findall(ip_regex, data):
            if IOCValidator.validate_ip(ip):
                iocs["ip"].add(ip)

        for d in re.findall(IOCValidator.DOMAIN_REGEX, data):
            iocs["domain"].add(d)

        for u in re.findall(IOCValidator.URL_REGEX, data):
            iocs["url"].add(u)

        for h in re.findall(IOCValidator.HASH_REGEX, data):
            iocs["hash"].add(h)

        return iocs