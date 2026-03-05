from datetime import datetime

class Normalizer:

    def normalize(self, iocs, source):

        normalized = []

        for t, values in iocs.items():
            for v in values:

                normalized.append({
                    "indicator": v,
                    "type": t,
                    "source": source,
                    "timestamp": datetime.utcnow().isoformat()
                })

        return normalized