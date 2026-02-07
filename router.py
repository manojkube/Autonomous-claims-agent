class ClaimRouter:

    def __init__(self, data, missing_fields):
        self.data = data
        self.missing_fields = missing_fields
        self.description = (data["Incident Information"]["Description"] or "").lower()
        self.damage = data["Asset Details"]["Estimated Damage"]
        self.claim_type = (data["Other Mandatory Fields"]["Claim Type"] or "").lower()

        # rule priority list
        self.rules = [
            self.fraud_rule,
            self.missing_rule,
            self.injury_rule,
            self.fasttrack_rule
        ]

    # ---- RULES ----
    # Implements rule-based routing engine
    def fraud_rule(self):
        fraud_words = ["fraud", "staged", "inconsistent"]
        for word in fraud_words:
            if word in self.description:
                return "Investigation", "Fraud keywords detected in description"
        return None

    def missing_rule(self):
        if self.missing_fields:
            return "Manual Review", "One or more mandatory fields missing"
        return None

    def injury_rule(self):
        if "injury" in self.claim_type:
            return "Specialist Queue", "Injury claim"
        return None

    def fasttrack_rule(self):
        if self.damage is not None and self.damage < 25000:
            return "Fast Track", "Estimated damage below fast-track threshold"
        return None

    # ---- ROUTER ----

    def route(self):
        for rule in self.rules:
            result = rule()
            if result:
                return result

        return "Standard Review", "Normal processing"
