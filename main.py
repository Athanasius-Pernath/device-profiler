from pathlib import Path

from dp.pcap_source import PCAPSource
from dp.fingerprint import FeatureExtractor
from dp.comparator import DeviceComparator

def main():
    extractor = FeatureExtractor()
    comparator = DeviceComparator()

    source_a = PCAPSource( Path("data/captures_IoT-Sentinel/TP-LinkPlugHS100/Setup-A-1-STA.pcap"), "00:b5:6d:06:08:ba" )
    source_b = PCAPSource( Path("data/captures_IoT-Sentinel/TP-LinkPlugHS100/Setup-A-1-STA.pcap"), "50:c7:bf:00:fc:a3" )
    fingerprint_a = extractor.from_source(source_a, "DavidElectro")
    fingerprint_b = extractor.from_source(source_b, "TpLinkTechno")

    score = comparator.compare( fingerprint_a, fingerprint_b)
    print(fingerprint_a.features)
    print(fingerprint_b.features)

    print(f"Similarity: {score:.1%}")

if __name__ == "__main__":
    main()
