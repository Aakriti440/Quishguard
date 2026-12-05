
from urllib.parse import urlparse, parse_qs
import ipaddress
import math
from collections import Counter


def calculate_entropy(value):
    """Calculate the Shannon entropy of a string."""

    if not value:
        return 0.0

    counts = Counter(value)
    length = len(value)

    entropy = 0

    for count in counts.values():
        probability = count / length
        entropy -= probability * math.log2(probability)

    return round(entropy, 4)


def extract_url_features(url):
    """Extract numerical and structural features from a URL."""

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    if not hostname:
        raise ValueError("Invalid URL: hostname is missing")

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(parsed.path),
        "query_length": len(parsed.query),
        "number_of_dots": url.count("."),
        "number_of_hyphens": url.count("-"),
        "number_of_underscores": url.count("_"),
        "number_of_slashes": url.count("/"),
        "number_of_digits": sum(c.isdigit() for c in url),
        "number_of_parameters": len(parse_qs(parsed.query)),
        "number_of_subdomains": max(0, len(hostname.split(".")) - 2),
        "has_ip_address": has_ip,
        "uses_https": int(parsed.scheme == "https"),
        "url_entropy": calculate_entropy(url)
    }

    return features


if __name__ == "__main__":

    user_url = input("Enter a URL to analyse: ")

    try:
        extracted_features = extract_url_features(user_url)

        print("\n===== QUISHGUARD FEATURE EXTRACTION =====")

        for feature, value in extracted_features.items():
            print(f"{feature}: {value}")

        print("\nFeature extraction completed.")

    except ValueError as error:
        print("Error:", error)
