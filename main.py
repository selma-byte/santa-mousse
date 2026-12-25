
import re
import ipaddress
from urllib.parse import urlparse

# ==========================================
#             SANTA MOUSSE
#       Christmas Cybersecurity Project
# ==========================================

RED_FLAGS = [
    "login",
    "verify",
    "password",
    "bank",
    "gift",
    "free",
    "prize",
    "claim",
    "urgent",
    "account",
    "suspended",
    "payment",
    "bonus",
    "delivery"
]


def analyze_url(url):

    score = 0
    warnings = []

    # 1. Check HTTPS
    if not url.lower().startswith("https://"):
        score += 2
        warnings.append("Website does not use HTTPS.")

    # 2. Check URL length
    if len(url) > 75:
        score += 1
        warnings.append("URL is unusually long.")

    # 3. Check suspicious words
    for word in RED_FLAGS:
        if word in url.lower():
            score += 1
            warnings.append(f"Suspicious keyword detected: {word}")

    # 4. Check for IP address instead of domain
    try:
        hostname = urlparse(url).hostname

        if hostname:
            try:
                ipaddress.ip_address(hostname)
                score += 3
                warnings.append(
                    "Website uses an IP address instead of a domain."
                )
            except ValueError:
                pass
        else:
            score += 2
            warnings.append("Invalid or missing hostname.")

    except Exception:
        score += 2
        warnings.append("Could not properly parse the URL.")

    # 5. Check for @ symbol
    if "@" in url:
        score += 2
        warnings.append("URL contains an @ symbol.")

    # 6. Check for too many subdomains
    hostname = urlparse(url).hostname

    if hostname and hostname.count(".") > 3:
        score += 2
        warnings.append("Unusually many subdomains.")

    return score, warnings


def display_result(url):

    score, warnings = analyze_url(url)

    print("\n" + "=" * 45)
    print("          SANTA MOUSSE SECURITY REPORT")
    print("=" * 45)

    print(f"\nScanned URL: {url}")
    print(f"Risk score: {score}")

    if score >= 5:
        print("\n[HIGH RISK] Suspicious URL!")
    elif score >= 2:
        print("\n[MEDIUM RISK] Be careful!")
    else:
        print("\n[LOW RISK] No obvious warning signs.")

    if warnings:
        print("\nSecurity warnings:")

        for warning in warnings:
            print(f"  [!] {warning}")

    else:
        print("\nNo suspicious indicators detected.")

    print("\nRemember: A low score does NOT guarantee safety.")
    print("=" * 45)


def main():

    print("""
    =====================================
              SANTA MOUSSE
       CHRISTMAS CYBERSECURITY EDITION
    =====================================

       Protect your Christmas online!
       Don't let hackers steal your gifts.
    """)

    while True:

        url = input("\nEnter a URL to scan (or 'exit'): ").strip()

        if url.lower() == "exit":
            print("\nSanta Mousse Security System shutting down...")
            print("Merry Christmas! Stay Cyber Safe!")
            break

        if not url:
            print("Please enter a URL.")
            continue

        display_result(url)


if __name__ == "__main__":
    main()
