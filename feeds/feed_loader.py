import requests
import os

class FeedLoader:

    @staticmethod
    def load_feed(source):

        if source.startswith("http"):
            r = requests.get(source, timeout=10)
            r.raise_for_status()
            return r.text

        if os.path.exists(source):
            with open(source) as f:
                return f.read()

        raise Exception("Invalid feed source")