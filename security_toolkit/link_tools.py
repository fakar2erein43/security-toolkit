def check_link(url):
    warnings = []
    if url.count(".") > 3:
        warnings.append("Unusually long domain with many dots")
    if any(c.isdigit() for c in url.split("/")[2].split(".")[0]) if "//" in url else False:
        warnings.append("Domain contains numbers, which is uncommon")
    if "@" in url:
        warnings.append("Contains @ symbol, often used to hide the real destination")
    if not url.startswith("https://"):
        warnings.append("Not using HTTPS (not encrypted)")
    suspicious_words = ["login", "verify", "secure", "account", "update"]
    if any(w in url.lower() for w in suspicious_words):
        warnings.append("Contains words commonly used in phishing links")
    return warnings
