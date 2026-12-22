import re

def check_link(url):
    warnings = []

    if not url.startswith("https://"):
        warnings.append("Link does not use HTTPS (not encrypted)")

    suspicious_words = ["login", "verify", "update", "secure", "account", "banking"]
    for word in suspicious_words:
        if word in url.lower():
            warnings.append("Contains suspicious word: " + word)

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        warnings.append("Uses a raw IP address instead of a domain name")

    if url.count("-") > 3:
        warnings.append("Too many hyphens, common in fake domains")

    lookalikes = {
        "paypa1": "paypal",
        "arnazon": "amazon",
        "goog1e": "google",
        "rnicrosoft": "microsoft"
    }
    for fake, real in lookalikes.items():
        if fake in url.lower():
            warnings.append("Looks like it's impersonating: " + real)

    return warnings

url = input("Enter a link to check: ")
warnings = check_link(url)

if warnings:
    print("\nWarning! This link looks suspicious:")
    for w in warnings:
        print("-", w)
else:
    print("\nNo obvious red flags found (still be careful).")
