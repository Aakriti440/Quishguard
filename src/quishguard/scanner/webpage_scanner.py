
from playwright.sync_api import sync_playwright


def analyse_webpage(url):

    results = {
        "url": url,
        "title": None,
        "page_url": None,
        "password_fields": 0,
        "forms": 0,
        "external_links": 0,
        "iframes": 0,
        "indicators": []
    }

    try:
        with sync_playwright() as playwright:

            browser = playwright.chromium.launch(
                headless=True
            )

            page = browser.new_page()

            # Set a maximum navigation time
            response = page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=15000
            )

            results["page_url"] = page.url
            results["title"] = page.title()

            # Inspect webpage elements
            results["password_fields"] = page.locator(
                'input[type="password"]'
            ).count()

            results["forms"] = page.locator(
                "form"
            ).count()

            results["iframes"] = page.locator(
                "iframe"
            ).count()

            # Identify links pointing to other hostnames
            links = page.locator("a[href]").evaluate_all(
                """elements => elements.map(
                    element => element.href
                )"""
            )

            from urllib.parse import urlparse

            original_host = urlparse(url).hostname

            external_links = set()

            for link in links:
                link_host = urlparse(link).hostname

                if link_host and link_host != original_host:
                    external_links.add(link_host)

            results["external_links"] = len(external_links)

            # Basic inspection indicators
            if results["password_fields"] > 0:
                results["indicators"].append(
                    "Password input fields detected"
                )

            if results["forms"] > 0:
                results["indicators"].append(
                    "HTML forms detected"
                )

            if results["iframes"] > 0:
                results["indicators"].append(
                    "Embedded iframes detected"
                )

            if response and response.status >= 400:
                results["indicators"].append(
                    f"HTTP error status: {response.status}"
                )

            browser.close()

    except Exception as error:
        results["indicators"].append(
            f"Analysis error: {str(error)}"
        )

    return results


if __name__ == "__main__":

    target_url = input("Enter webpage URL to analyse: ")

    if not target_url.startswith(("http://", "https://")):
        target_url = "https://" + target_url

    report = analyse_webpage(target_url)

    print("\n===== QUISHGUARD WEBPAGE ANALYSIS =====")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nWebpage analysis completed.")
