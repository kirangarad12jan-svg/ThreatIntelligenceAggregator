from collections import defaultdict

class CorrelationEngine:

    def correlate(self, normalized):

        freq = defaultdict(int)

        for ioc in normalized:
            freq[ioc["indicator"]] += 1

        results = []

        for indicator, count in freq.items():

            if count >= 4:
                severity = "HIGH"
            elif count >= 2:
                severity = "MEDIUM"
            else:
                severity = "LOW"

            results.append({
                "indicator": indicator,
                "count": count,
                "severity": severity
            })

        return results