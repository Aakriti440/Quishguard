from quishguard.scanner.url_scanner import extract_url_features
from quishguard.scanner.webpage_scanner import analyse_webpage

def run_quishguard():

    url = input("Enter URL to scan: ").strip()

    print("\nStarting QuishGuard analysis...")

    # Step 1: Extract URL features
    print("\n[1] Extracting URL features...")

    try:
        url_features = extract_url_features(url)

        for feature, value in url_features.items():
            print(f"{feature}: {value}")

    except ValueError as error:
        print("URL inspection failed:", error)
        return

    # Step 2: Analyse webpage
    print("\n[2] Analysing webpage...")

    webpage_results = analyse_webpage(url_features.get("url", url))

    print("\n[3] Webpage analysis results")

    for key, value in webpage_results.items():
        print(f"{key}: {value}")

    print("\n===== QUISHGUARD INITIAL REPORT =====")
    print("URL:", url)
    print("URL features extracted:", len(url_features))
    print("Webpage title:", webpage_results["title"])
    print("Password fields:", webpage_results["password_fields"])
    print("Forms:", webpage_results["forms"])

    print("\nInitial analysis completed.")
    print("No machine-learning verdict has been generated yet.")


if __name__ == "__main__":
    run_quishguard()
