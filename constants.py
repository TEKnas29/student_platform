STATUS_ORDER = [
    "Building Application",
    "Application Submitted to University",
    "Offer Received",
    "Offer Accepted by Student",
    "Visa Approved",
    "Dropped"
]

STATUS_WEIGHT = {s: i+1 for i, s in enumerate(STATUS_ORDER)}
