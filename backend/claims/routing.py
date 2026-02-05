MANDATORY_FIELDS = [
'policy_number',
'insured_name',
'date_of_loss',
'location',
'description',
'claim_type',
'estimated_damage'
]

FRAUD_KEYWORDS = ['fraud', 'staged', 'inconsistent']

def validate_fields(data):
    return [field for field in MANDATORY_FIELDS if not data.get(field)]

def route_claim(data, missing_fields):
    description = (data.get('description') or '').lower()


    if missing_fields:
        return "Manual Review", "Mandatory fields missing"


    if data.get('claim_type') == 'injury':
        return "Specialist Queue", "Injury claim detected"


    if any(word in description for word in FRAUD_KEYWORDS):
        return "Investigation Flag", "Fraud indicators found"


    if data.get('estimated_damage', 0) < 25000:
        return "Fast-track", "Estimated damage below threshold"


    return "Manual Review", "Default routing applied"