
import re
import ipaddress
from urllib.parse import urlparse

# ==============================================
#                  SANTA MOUSSE
#          CHRISTMAS SCAM INTELLIGENCE
# ==============================================

SCAM_PATTERNS = {
    "Christmas Gift Scam": [
        "gift", "prize", "free", "claim", "giveaway"
    ],
    "Fake Delivery Scam": [
        "delivery", "parcel", "package", "tracking", "shipment"
    ],
    "Gift Card Scam": [
        "giftcard", "gift-card", "voucher", "redeem"
    ],
    "Fake Charity Scam": [
        "charity", "donation", "donate", "fundraiser"
    ],
    "Fake Christmas Contest": [
        "santa", "christmas", "contest", "winner", "reward"
    ],
    "Account Theft Attempt": [
        "login", "password", "verify", "account", "credential"
    ]
}

SHORTENERS = [
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
    "cutt.ly",
    "shorturl.at"
]


def analyze_url(url):

    score = 0
    findings = []
    detected_categories = []

    # Prepare URL
    url = url.strip()

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        parsed = urlparse("//" + url)
    else:
        parsed = urlparse(url)

    hostname = parsed.hostname or ""
    url_lower = url.lower()

    def add_finding(points, message):
        nonlocal score
        score += points
        findings.append((points, message))

    # 1. Check URL validity
    if not hostname or "." not in hostname:
        add_finding(3, "Invalid or suspicious hostname.")

    # 2. Check HTTPS
    if parsed.scheme.lower() != "https":
        add_finding(2, "Website does not use HTTPS.")

    # 3. Christmas scam intelligence
    for category, keywords in SCAM_PATTERNS.items():

        matches = [
            word for word in keywords
            if word in url_lower
        ]

        # Require multiple related indicators
        # to avoid flagging every ordinary occurrence.
        if len(matches) >= 2:

            detected_categories.append(category)

            add_finding(
                2,
                f"{category} indicators: {', '.join(matches)}"
            )

    # 4. Detect urgent language
    urgent_words = ["urgent", "immediately", "expire", "limited"]
    action_words = ["claim", "verify", "login", "pay", "update"]

    if (
        any(word in url_lower for word in urgent_words)
        and any(word in url_lower for word in action_words)
    ):
        add_finding(2, "Urgency combined with a requested action.")

    # 5. Check for IP address instead of domain
    if hostname:
        try:
            ipaddress.ip_address(hostname)
            add_finding(3, "Website uses an IP address instead of a domain.")
        except ValueError:
            pass

    # 6. Detect URL shorteners
    if hostname.lower() in SHORTENERS:
        add_finding(2, "URL uses a shortened link that hides its destination.")

    # 7. Detect suspicious domain structure
    if hostname.count(".") > 3:
        add_finding(2, "Unusually many subdomains.")

    # 8. Detect encoded internationalized domain names
    if "xn--" in hostname.lower():
        add_finding(2, "Domain contains encoded international characters.")

    # 9. Detect misleading @ symbol
    if "@" in parsed.netloc:
        add_finding(3, "URL contains user information before the hostname.")

    # 10. Check URL length
    if len(url) > 100:
        add_finding(1, "URL is unusually long.")

    return score, findings, detected_categories


def display_result(url):

    score, findings, categories = analyze_url(url)

    print("\n" + "=" * 55)
    print("             SANTA MOUSSE")
    print("          SCAM INVESTIGATION")
    print("=" * 55)

    print(f"\nTARGET: {url}")

    # Risk classification
    if score >= 7:
        risk = "HIGH"
    elif score >= 3:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    print(f"\nRISK SCORE: {score}")
    print(f"RISK LEVEL: {risk}")

    # Threat categories
    print("\nTHREAT INTELLIGENCE:")

    if categories:
        for category in categories:
            print(f"  [!] {category}")
    else:
        print("  No specific Christmas scam pattern identified.")

    # Investigation findings
    print("\nINVESTIGATION FINDINGS:")

    if findings:
        for points, message in findings:
            print(f"  [+{points}] {message}")
    else:
        print("  No obvious suspicious indicators detected.")

    # Security advice
    print("\nSECURITY RECOMMENDATION:")

    if risk == "HIGH":
        print("  Do not enter personal or financial information.")
        print("  Avoid interacting with this link.")
        print("  Verify the offer through an official website.")

    elif risk == "MEDIUM":
        print("  Be cautious before opening this link.")
        print("  Verify the sender and the destination domain.")

    else:
        print("  No major warning signs were detected.")
        print("  Still verify the website before trusting it.")

    print("\n" + "-" * 55)
    print("VERDICT: This is a heuristic assessment, not proof.")
    print("A low score does NOT guarantee that a URL is safe.")
    print("=" * 55)


def main():

    print("""
    =================================================
                    SANTA MOUSSE
             CHRISTMAS SCAM INTELLIGENCE
    =================================================

       Your Christmas Cybersecurity Guardian!

       Detect suspicious Christmas offers,
       fake deliveries and online scams.

    =================================================
    """)

    while True:

        url = input("\nEnter a URL to investigate (or 'exit'): ").strip()

        if url.lower() == "exit":
            print("\nSanta Mousse investigation complete.")
            print("Merry Christmas! Stay Cyber Safe!")
            break

        if not url:
            print("Please enter a URL.")
            continue

        display_result(url)


if __name__ == "__main__":
    main()
