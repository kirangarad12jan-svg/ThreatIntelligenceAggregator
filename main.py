import os
import sys
import json
import csv
import requests
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from feeds.feed_loader import FeedLoader
from core.parser import IOCParser
from core.normalizer import Normalizer
from core.correlation import CorrelationEngine
from exporters.blocklist_generator import BlocklistGenerator
from exporters.report_generator import ReportGenerator

def main():

    with open("config.json") as f:
        config = json.load(f)

    parser = IOCParser()
    normalizer = Normalizer()
    correlator = CorrelationEngine()

    normalized_all = []

    for feed in config["feeds"]:

        raw = FeedLoader.load_feed(feed)
        parsed = parser.parse(raw)
        normalized = normalizer.normalize(parsed, feed)

        normalized_all.extend(normalized)

    correlated = correlator.correlate(normalized_all)

    os.makedirs(config["output_dir"], exist_ok=True)

    BlocklistGenerator().export(correlated, config["output_dir"])

    report = ReportGenerator().generate(
        len(config["feeds"]),
        normalized_all,
        correlated
    )

    print("Threat Intelligence Report")
    print(report)


if __name__ == "__main__":
    main()