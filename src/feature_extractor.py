"""
feature_extractor.py

Converts raw keystroke events into the
31 DSL-StrongPassword timing features.

Password:
.tie5Roanl
"""

import numpy as np


PASSWORD = [
    ".",
    "t",
    "i",
    "e",
    "5",
    "Shift",
    "r",
    "o",
    "a",
    "n",
    "l",
    "Return"
]


class FeatureExtractor:

    @staticmethod
    def extract(events):

        downs = {}
        ups = {}

        # -----------------------------------
        # Separate key down / key up
        # -----------------------------------

        for event in events:

            key = event["key"]

            if key == "Enter":
                key = "Return"

            if event["type"] == "down":
                downs[key] = event["time"]

            elif event["type"] == "up":
                ups[key] = event["time"]

        features = []

        # -----------------------------------
        # Hold Times
        # -----------------------------------

        hold = {}

        for key in PASSWORD:

            if key in downs and key in ups:

                hold[key] = ups[key] - downs[key]

            else:

                hold[key] = 0

        # -----------------------------------
        # Flight Times
        # -----------------------------------

        def dd(k1, k2):

            if k1 in downs and k2 in downs:
                return downs[k2] - downs[k1]

            return 0

        def ud(k1, k2):

            if k1 in ups and k2 in downs:
                return downs[k2] - ups[k1]

            return 0

        # -----------------------------------
        # Build feature vector
        # EXACT ORDER
        # -----------------------------------

        features.extend([

            hold["."],

            dd(".", "t"),
            ud(".", "t"),

            hold["t"],

            dd("t", "i"),
            ud("t", "i"),

            hold["i"],

            dd("i", "e"),
            ud("i", "e"),

            hold["e"],

            dd("e", "5"),
            ud("e", "5"),

            hold["5"],

            dd("5", "Shift"),
            ud("5", "Shift"),

            hold["Shift"],

            dd("Shift", "r"),
            ud("Shift", "r"),

            hold["r"],

            dd("r", "o"),
            ud("r", "o"),

            hold["o"],

            dd("o", "a"),
            ud("o", "a"),

            hold["a"],

            dd("a", "n"),
            ud("a", "n"),

            hold["n"],

            dd("n", "l"),
            ud("n", "l"),

            hold["l"],

            dd("l", "Return"),
            ud("l", "Return"),

            hold["Return"]

        ])

        return np.array(features, dtype=np.float32)

    @staticmethod
    def validate(events):

        keys = []

        for e in events:

            if e["type"] == "down":

                k = e["key"]

                if k == "Enter":
                    k = "Return"

                keys.append(k)

        return keys == PASSWORD