class ValidatorAgent:

    def validate(self, profile):

        required_fields = [
            "executive_summary",
            "basic_details",
            "biography",
            "career_timeline",
            "education",
            "interests",
            "estimated_net_worth",
            "recent_news",
            "references",
            "missing_information"
        ]

        missing = []

        for field in required_fields:
            if field not in profile:
                missing.append(field)

        profile["validation"] = {
            "valid": len(missing) == 0,
            "missing_fields": missing
        }

        return profile