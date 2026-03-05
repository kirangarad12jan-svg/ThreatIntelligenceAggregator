import json
import csv

class BlocklistGenerator:

    def export(self, indicators, output_dir):

        with open(f"{output_dir}/blocklist.json","w") as f:
            json.dump(indicators, f, indent=4)

        with open(f"{output_dir}/blocklist.csv","w") as f:
            writer = csv.writer(f)
            writer.writerow(["indicator","count","severity"])

            for i in indicators:
                writer.writerow(
                    [i["indicator"], i["count"], i["severity"]]
                )