from statistics import mean

from dp.models import DeviceFingerprint

class DeviceComparator:

    @staticmethod
    def relative_distance(a: float, b: float) -> float:
        denominator = max(abs(a), abs(b))
        if denominator == 0:
            return 0.0

        return abs(a - b) / denominator

    # returns scale of similarity. Identical fingerprints would result in 1.0
    def compare(self, first: DeviceFingerprint, second: DeviceFingerprint) -> float:
        
        if first.features.keys() != second.features.keys():
            raise ValueError("Incompatible fingerprint features")
        if not first.features:
            raise ValueError("Empty fingerprint")

        distances = [
            self.relative_distance(first.features[feature], second.features[feature])
            for feature in first.features
        ]
        return 1.0 - mean(distances)
