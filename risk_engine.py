def detect_esg_risk(emission, compliance):

    if emission > 180:
        return "High ESG Risk"

    elif compliance < 70:
        return "Compliance Warning"

    else:
        return "Sustainability Stable"