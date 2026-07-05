from shared_state import SharedState
from mcp_servers import VisionMCPServer, LogisticsMCPServer, RewardsMCPServer
from skills import VisionSkills, RoutingSkills, RewardSkills, VoiceSkills, SafetySkills

class VisionAgent:
    def __init__(self, mcp_server: VisionMCPServer):
        self.mcp_server = mcp_server
        self.skills = VisionSkills()

    def process_waste_photo(self, image_input) -> dict:
        analysis = self.mcp_server.analyze_waste_image(image_input)
        is_valid, reason = self.skills.validate_image(analysis)
        
        if not is_valid:
            return {
                "success": False,
                "error": reason,
                "classification": "none",
                "scrap_value": 0.0,
                "split": {},
                "upcycling_suggestion": "None"
            }
        
        return {
            "success": True,
            "classification": self.skills.classify_waste(analysis),
            "scrap_value": self.skills.estimate_scrap_value(analysis),
            "split": analysis.get("split", {}),
            "upcycling_suggestion": analysis.get("upcycling_suggestion", "")
        }


class RoutingAgent:
    def __init__(self, mcp_server: LogisticsMCPServer):
        self.mcp_server = mcp_server
        self.skills = RoutingSkills()

    def get_logistics_status(self) -> dict:
        return self.mcp_server.ping_test_couriers()

    def route_request(self, pincode: str) -> dict:
        status_map = self.get_logistics_status()
        
        # Check if we have any direct partner available
        has_courier = any(status_map.values())
        
        # Simulating Logistics MCPServer call
        pickup_res = self.mcp_server.request_pickup(pincode, 0.0)
        
        decision = self.skills.make_routing_decision(pincode, pickup_res.get("success", False))
        
        if decision == "direct_pickup":
            return {
                "service_type": "pickup",
                "success": True,
                "partner": pickup_res.get("partner", "DHL"),
                "estimated_pickup_time": pickup_res.get("estimated_pickup_time", "Tomorrow"),
                "tracking_number": pickup_res.get("tracking_number", ""),
                "instruction": f"Courier {pickup_res.get('partner')} will arrive to collect waste."
            }
        elif decision == "post_office_fallback":
            guidance = self.skills.get_post_office_guidance(pickup_res.get("shipping_label", "Atero Plant"))
            return {
                "service_type": "post_office_fallback",
                "success": False,
                "instruction": pickup_res.get("fallback_instruction", ""),
                "shipping_label": pickup_res.get("shipping_label", ""),
                "guidance_details": guidance,
                "hub_branch": pickup_res.get("hub_branch", "Local Branch")
            }
        else:
            return {
                "service_type": "self_drop",
                "success": False,
                "instruction": "Please drop your waste at the nearest recycling center for instant cash.",
                "maps_link": "https://www.google.com/maps/search/?api=1&query=recycling+center+near+me"
            }


class RewardAgent:
    def __init__(self, mcp_server: RewardsMCPServer):
        self.mcp_server = mcp_server
        self.skills = RewardSkills()

    def get_tier(self, weight: float, days: int) -> str:
        return self.skills.calculate_tier(weight, days)

    def get_coupons(self, region: str, tier: str) -> list:
        return self.mcp_server.get_tier_coupons(region, tier)

    def release_reward(self, region: str, tier: str, category: str) -> str:
        return self.mcp_server.generate_coupon(region, tier, category)

    def get_milestone_progress(self, weight: float, days: int) -> dict:
        return self.skills.get_milestone_status(weight, days)


class VoiceAgent:
    def __init__(self):
        self.skills = VoiceSkills()

    def listen(self, audio_transcript: str) -> dict:
        """
        Processes an audio transcript.
        Returns detected language and any extracted entities (location, pincode, etc.)
        """
        lang = self.skills.detect_language(audio_transcript)
        entities = self.skills.extract_entities(audio_transcript)
        return {
            "language": lang,
            "entities": entities
        }


class SafetyAgent:
    def __init__(self):
        self.skills = SafetySkills()

    def validate_input(self, text: str) -> dict:
        """Checks text for off-topic, spam, and domain enforcement"""
        if self.skills.check_text_spam(text):
            return {
                "is_safe": False,
                "reason": "Input detected as spam. Please enter valid text."
            }
            
        if not self.skills.is_eco_related(text):
            return {
                "is_safe": False,
                "reason": "TerraHeal AI is locked to the eco-recycling and waste management domain. Let's keep our focus on saving the planet! 🌍"
            }
            
        return {
            "is_safe": True,
            "reason": ""
        }


class Orchestrator:
    def __init__(self):
        self.state = SharedState()
        
        # Instantiate MCP Servers
        self.vision_mcp = VisionMCPServer()
        self.logistics_mcp = LogisticsMCPServer()
        self.rewards_mcp = RewardsMCPServer()
        
        # Instantiate Agents
        self.vision_agent = VisionAgent(self.vision_mcp)
        self.routing_agent = RoutingAgent(self.logistics_mcp)
        self.reward_agent = RewardAgent(self.rewards_mcp)
        self.voice_agent = VoiceAgent()
        self.safety_agent = SafetyAgent()

    def handle_voice_command(self, audio_transcript: str) -> dict:
        # 1. Safety Check
        safety = self.safety_agent.validate_input(audio_transcript)
        if not safety["is_safe"]:
            return {
                "status": "error",
                "message": safety["reason"],
                "entities": {}
            }
            
        # 2. Voice Agent Processing
        voice_res = self.voice_agent.listen(audio_transcript)
        detected_lang = voice_res["language"]
        entities = voice_res["entities"]
        
        # Synchronize language in shared state
        self.state.user_language = detected_lang
        
        # Extract location/pincode if present
        if "location" in entities:
            self.state.location = entities["location"]
        if "pincode" in entities:
            self.state.pincode = entities["pincode"]
            
        # Prepare multilingual response
        responses = {
            "English": f"EcoVoice: I heard you. Language set to English. Extracted details: {entities}",
            "Telugu": f"EcoVoice: నేను విన్నాను. భాష తెలుగులోకి మార్చబడింది. సేకరించిన వివరాలు: {entities}",
            "Hindi": f"EcoVoice: मैंने सुना। भाषा हिंदी में सेट की गई। निकाले गए विवरण: {entities}",
            "Kannada": f"EcoVoice: ನಾನು ಕೇಳಿದೆ. ಭಾಷೆ ಕನ್ನಡಕ್ಕೆ ಬದಲಾಗಿದೆ. ವಿವರಗಳು: {entities}",
            "Tamil": f"EcoVoice: நான் கேட்டேன். மொழி தமிழாக மாற்றப்பட்டது. விவரங்கள்: {entities}",
            "Spanish": f"EcoVoice: Te escuché. Idioma en Español. Detalles: {entities}",
            "German": f"EcoVoice: Ich habe dich gehört. Sprache auf Deutsch. Details: {entities}",
            "French": f"EcoVoice: Je vous ai entendu. Langue en Français. Détails: {entities}"
        }
        
        msg = responses.get(detected_lang, responses["English"])
        
        return {
            "status": "success",
            "message": msg,
            "entities": entities,
            "language": detected_lang
        }

    def process_waste_photo(self, image_input) -> dict:
        # Vision agent checks
        res = self.vision_agent.process_waste_photo(image_input)
        if not res["success"]:
            return res
            
        # Add scrap value and update state
        # In a real flow, the scrap value is shown first, but weight is verified later.
        # We store it temporarily.
        return res

    def confirm_courier_weight(self, weight: float) -> str:
        self.state.add_to_bag(weight)
        self.state.verification_status = "Verified"
        return f"Weight {weight} KG successfully verified by Courier! Tier upgraded to: {self.state.reward_status}."

    def add_to_eco_bag(self, weight: float, days: int) -> dict:
        self.state.eco_bag_weight += weight
        self.state.recycling_days += days
        self.state.update_tier()
        
        # Get milestone status
        progress = self.reward_agent.get_milestone_progress(self.state.eco_bag_weight, self.state.recycling_days)
        return {
            "total_weight": self.state.eco_bag_weight,
            "total_days": self.state.recycling_days,
            "tier": self.state.reward_status,
            "progress_percent": progress["progress_percent"],
            "days_remaining": progress["days_remaining"],
            "weight_remaining": progress["weight_remaining"]
        }

    def request_routing(self, pincode: str) -> dict:
        # Update pincode in state
        self.state.pincode = pincode
        routing_res = self.routing_agent.route_request(pincode)
        self.state.service_type = routing_res["service_type"]
        return routing_res

    def claim_reward(self, category: str) -> str:
        # Determine region from state language
        region = "India" if self.state.user_language in ["Telugu", "Hindi", "Kannada", "Tamil", "English-IN"] else "Global"
        coupon = self.reward_agent.release_reward(region, self.state.reward_status, category)
        self.state.unlocked_coupons.append(coupon)
        return coupon
