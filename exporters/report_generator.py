class ReportGenerator:

    def generate(self, feeds, normalized, correlated):

        report = {
            "feeds_processed": feeds,
            "total_iocs": len(normalized),
            "correlated_iocs": len(correlated)
        }

        return report