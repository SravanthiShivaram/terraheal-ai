import re

class VisionSkills:
    @staticmethod
    def classify_waste(analysis_result: dict) -> str:
        return analysis_result.get("classification", "none")

    @staticmethod
    def validate_image(analysis_result: dict) -> tuple:
        """Returns (is_valid: bool, reason: str)"""
        is_valid = analysis_result.get("is_valid", True)
        reason = analysis_result.get("rejection_reason", "")
        return is_valid, reason

    @staticmethod
    def estimate_scrap_value(analysis_result: dict) -> float:
        return analysis_result.get("scrap_value", 0.0)


class RoutingSkills:
    @staticmethod
    def make_routing_decision(pincode: str, has_courier: bool) -> str:
        """Returns service availability type: 'direct_pickup', 'post_office_fallback', or 'self_drop'"""
        if not pincode:
            return "self_drop"
        if has_courier:
            return "direct_pickup"
        return "post_office_fallback"

    @staticmethod
    def get_post_office_guidance(shipping_label: str) -> str:
        return (
            f"Please package your e-waste safely, print the shipping label below, "
            f"and drop it off at the nearest Post Office. We will cover the postage!\n\n"
            f"Shipping Label:\n-----------------------------\n"
            f"Recipient: {shipping_label}\n"
            f"Postage: FREE (Prepaid by TerraHeal AI)\n-----------------------------"
        )


class RewardSkills:
    @staticmethod
    def calculate_tier(weight: float, days: int) -> str:
        if weight >= 15.0 and days >= 30:
            return "Gold"
        elif weight >= 5.0:
            return "Silver"
        else:
            return "Bronze"

    @staticmethod
    def get_milestone_status(weight: float, days: int) -> dict:
        """Returns status representation for Screen 3/5"""
        progress_pct = min(100, int((weight / 15.0) * 50) + int((days / 30) * 50))
        return {
            "progress_percent": progress_pct,
            "days_remaining": max(0, 30 - days),
            "weight_remaining": max(0.0, 15.0 - weight),
            "tier": RewardSkills.calculate_tier(weight, days)
        }


class VoiceSkills:
    @staticmethod
    def detect_language(audio_transcript: str) -> str:
        # A simple keyword based language detection to demonstrate multilingual voice interaction
        text = audio_transcript.lower()
        
        telugu_keywords = ["నమస్కారం", "తెలుగు", "సహాయం", "ప్రొద్దుటూరు", "సంచీ", "బహుమతి", "తిరిగి", "అవును"]
        hindi_keywords = ["नमस्ते", "हिंदी", "मदद", "कचरा", "इनाम", "कूपन", "पता", "हाँ", "नमस्ते", "कहाँ"]
        kannada_keywords = ["ನಮಸ್ಕಾರ", "ಕನ್ನಡ", "ಸಹಾಯ", "ಕಸ", "ಬ್ಯಾಗ್", "ಬಹುಮಾನ", "ಹೌದು"]
        tamil_keywords = ["வணக்கம்", "தமிழ்", "உதவி", "குப்பை", "பை", "பரிசு", "ஆம்"]
        spanish_keywords = ["hola", "español", "ayuda", "basura", "premio", "bolsa", "sí", "donde"]
        german_keywords = ["hallo", "deutsch", "hilfe", "müll", "belohnung", "tasche", "ja"]
        french_keywords = ["bonjour", "français", "aide", "déchet", "récompense", "sac", "oui"]
        
        # Test if transcript contains any telugu script or keywords
        if any(kw in text for kw in telugu_keywords) or any(ord(c) >= 0x0C00 and ord(c) <= 0x0C7F for c in audio_transcript):
            return "Telugu"
        elif any(kw in text for kw in hindi_keywords) or any(ord(c) >= 0x0900 and ord(c) <= 0x097F for c in audio_transcript):
            return "Hindi"
        elif any(kw in text for kw in kannada_keywords) or any(ord(c) >= 0x0C80 and ord(c) <= 0x0CFF for c in audio_transcript):
            return "Kannada"
        elif any(kw in text for kw in tamil_keywords) or any(ord(c) >= 0x0B80 and ord(c) <= 0x0BFF for c in audio_transcript):
            return "Tamil"
        elif any(kw in text for kw in spanish_keywords):
            return "Spanish"
        elif any(kw in text for kw in german_keywords):
            return "German"
        elif any(kw in text for kw in french_keywords):
            return "French"
        
        return "English"

    @staticmethod
    def extract_entities(audio_transcript: str) -> dict:
        """
        Parses audio text for location, pincode, or weight.
        E.g. 'I am in Proddatur pincode 516360' -> {'location': 'Proddatur', 'pincode': '516360'}
        """
        entities = {}
        text = audio_transcript.lower()
        
        # Extract pincode: 6 consecutive digits
        pincode_match = re.search(r'\b\d{6}\b', text)
        if pincode_match:
            entities['pincode'] = pincode_match.group(0)
            
        # Extract weight: e.g. '12 kg' or '5 kilograms'
        weight_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:kg|kilogram|kilos|కేజీలు|किलोग्राम)', text)
        if weight_match:
            entities['weight'] = float(weight_match.group(1))

        # Extract locations (look for common towns or cities, especially Proddatur as mentioned in the prompt)
        locations = ["proddatur", "hyderabad", "bangalore", "mumbai", "delhi", "chennai"]
        for loc in locations:
            if loc in text:
                entities['location'] = loc.capitalize()
                
        # If Telugu name is used
        if "ప్రొద్దుటూరు" in text:
            entities['location'] = "Proddatur"
            
        return entities


class SafetySkills:
    @staticmethod
    def is_eco_related(query: str) -> bool:
        """Strict eco-domain enforcement"""
        eco_keywords = [
            "recycle", "recycling", "waste", "trash", "scrap", "garbage", "plastic", "e-waste",
            "battery", "cardboard", "bottle", "bag", "eco", "green", "pickup", "drop", "location",
            "reward", "coupon", "coin", "point", "milestone", "earth", "climate", "environment",
            "pincode", "courier", "post office", "atero", "hulladek", "dhl", "blue dart", "dtdc",
            "zomato", "swiggy", "amazon", "flipkart", "myntra", "walmart", "uber eats", "starbucks",
            "proddatur", "మట్టి", "రీసైక్లింగ్", "చెత్త", "ప్లాస్టిక్", "కచరా", "इनाम", "कूड़ा", "करकट"
        ]
        
        text = query.lower()
        # If empty or very short, let it pass (for system commands)
        if not text.strip():
            return True
            
        return any(kw in text for kw in eco_keywords)

    @staticmethod
    def check_text_spam(query: str) -> bool:
        """Detect repeated characters or typical spam content"""
        if len(query) > 500:
            return True
        # Simple repeated character check e.g. "aaaaaaa"
        if re.search(r'(.)\1{5,}', query.lower()):
            return True
        return False
