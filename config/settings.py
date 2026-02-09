# Configuration for Insurance Claims Agent

# Routing Thresholds
FAST_TRACK_THRESHOLD = 25000  # Amount in currency units

# Fraud Detection Keywords
FRAUD_KEYWORDS = [
    "fraud",
    "fraudulent", 
    "inconsistent",
    "staged",
    "suspicious",
    "fabricated",
    "false"
]

# Mandatory Fields
MANDATORY_FIELDS = [
    "policy_number",
    "policyholder_name",
    "date_of_loss",
    "location_of_loss",
    "description_of_accident",
    "claim_type",
    "estimated_damage"
]

# Claim Types that require specialist
SPECIALIST_CLAIM_TYPES = [
    "injury",
    "bodily injury",
    "personal injury",
    "medical"
]

# AI Model Configuration
ANTHROPIC_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4000

# File Processing
SUPPORTED_FORMATS = [".pdf", ".txt"]
