import re
from dateutil import parser


def normalize_text(text):
    """
    Normalize PDF text by removing extra spaces and line breaks
    """
    return " ".join(text.replace("\n", " ").split())


def extract_fields(raw_text):
    """
    Extract structured FNOL fields from raw PDF text
    """
    data = {}
    text = normalize_text(raw_text)

    # -------------------------
    # POLICY NUMBER
    # -------------------------
    match = re.search(
        r"POLICY NUMBER[:\s]*([A-Z0-9\-]+)",
        text,
        re.IGNORECASE
    )
    if match:
        data["policy_number"] = match.group(1)

    # -------------------------
    # INSURED NAME
    # -------------------------
    match = re.search(
        r"NAME OF INSURED[:\s]*([A-Z\s]+)",
        text,
        re.IGNORECASE
    )
    if match:
        data["insured_name"] = match.group(1).strip()

    # -------------------------
    # DATE OF LOSS
    # -------------------------
    match = re.search(
        r"DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})",
        text
    )
    if match:
        try:
            data["date_of_loss"] = parser.parse(
                match.group(1)
            ).date()
        except Exception:
            pass

    # -------------------------
    # LOCATION OF LOSS
    # -------------------------
    match = re.search(
        r"LOCATION OF LOSS[:\s]*(.*?)(CITY|COUNTRY|DESCRIPTION)",
        text,
        re.IGNORECASE
    )
    if match:
        data["location"] = match.group(1).strip()

    # -------------------------
    # DESCRIPTION OF ACCIDENT
    # -------------------------
    match = re.search(
        r"DESCRIPTION OF ACCIDENT(.*?)(INSURED VEHICLE|DRIVER|OWNER)",
        text,
        re.IGNORECASE
    )
    if match:
        data["description"] = match.group(1).strip()

    # -------------------------
    # CLAIM TYPE
    # -------------------------
    if re.search(r"INJURED|INJURY", text, re.IGNORECASE):
        data["claim_type"] = "injury"
    else:
        data["claim_type"] = "auto"

    # -------------------------
    # ESTIMATED DAMAGE
    # -------------------------
    match = re.search(
        r"ESTIMATE AMOUNT[:\s]*\$?([\d,]+)",
        text,
        re.IGNORECASE
    )
    if match:
        data["estimated_damage"] = float(
            match.group(1).replace(",", "")
        )

    return data
