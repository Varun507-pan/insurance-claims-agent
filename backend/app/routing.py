def route_claim(fields, missing, text):
    text_lower = text.lower()

    if missing:
        return "Manual Review", "Some mandatory fields missing"

    if "fraud" in text_lower or "inconsistent" in text_lower:
        return "Investigation", "Suspicious keywords detected"

    if fields.get("Claim Type", "").lower() == "injury":
        return "Specialist Queue", "Injury claim"

    try:
        damage = int(fields["Estimated Damage"].replace(",", ""))
        if damage < 25000:
            return "Fast Track", "Low damage amount"
    except:
        pass

    return "Normal Processing", "Default routing"
