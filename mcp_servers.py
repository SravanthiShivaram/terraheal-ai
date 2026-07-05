import os
import random
import json
from dotenv import load_dotenv
from PIL import Image

# Load environment variables
load_dotenv()

class VisionMCPServer:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY", "")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.client = None
        self.use_live_api = False
        
        # Check if the API key is valid (not empty and not the placeholder)
        if self.api_key and self.api_key.strip() != "<paste_your_key_here>":
            try:
                from google import genai
                # genai.Client automatically picks up GOOGLE_API_KEY from environment,
                # but we pass it explicitly to be safe.
                self.client = genai.Client(api_key=self.api_key)
                self.use_live_api = True
                print("VisionMCPServer initialized with live Gemini API.")
            except Exception as e:
                print(f"Failed to initialize live Gemini API client: {e}. Falling back to mock simulation.")
        else:
            print("No valid Gemini API key found. Running VisionMCPServer in mock simulation mode.")

    def analyze_waste_image(self, image_input) -> dict:
        """
        Analyzes the uploaded image.
        Returns a dictionary with keys:
          - is_valid: bool
          - rejection_reason: str (if invalid, e.g. "blurry", "spam", "off-topic")
          - classification: str (plastic / e-waste / mixed / none)
          - scrap_value: float (estimated scrap value in INR)
          - split: dict (percentages, e.g., {"plastic": 60, "metal": 40})
          - upcycling_suggestion: str
        """
        if not self.use_live_api:
            return self._mock_analyze(image_input)

        try:
            # Prepare the image for Gemini
            pil_image = None
            if isinstance(image_input, Image.Image):
                pil_image = image_input
            elif isinstance(image_input, str) and os.path.exists(image_input):
                pil_image = Image.open(image_input)
            
            if not pil_image:
                return {
                    "is_valid": False,
                    "rejection_reason": "No image or invalid format provided",
                    "classification": "none",
                    "scrap_value": 0.0,
                    "split": {},
                    "upcycling_suggestion": "None"
                }

            prompt = (
                "You are an expert waste classification and safety AI agent. Analyze the provided image and reply with a JSON object strictly containing the following fields:\n"
                "{\n"
                "  \"is_valid\": boolean (false if the image is blurry, spam, or off-topic like showing faces, cars, or random scenery not containing recyclable/scrap waste),\n"
                "  \"rejection_reason\": string (empty if valid; otherwise specify if it is 'blurry', 'spam', or 'off-topic'),\n"
                "  \"classification\": string (should be one of: 'plastic', 'e-waste', 'mixed', 'none'),\n"
                "  \"scrap_value\": number (estimated scrap value in Indian Rupees between 10 and 500),\n"
                "  \"split\": object (percentages of waste categories like plastic, e-waste, organic, metal, etc. summing to 100, e.g., {'plastic': 70, 'metal': 30}),\n"
                "  \"upcycling_suggestion\": string (a creative upcycling project idea, e.g., 'Make a pen stand from plastic bottles')\n"
                "}\n"
                "Do not include any markdown formatting or surrounding backticks. Just output the clean JSON string."
            )

            # Generate content using Google GenAI SDK
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[pil_image, prompt]
            )
            
            text = response.text.strip()
            # Clean possible markdown block markers
            if text.startswith("```"):
                lines = text.split("\n")
                if lines[0].startswith("```json") or lines[0].startswith("```"):
                    text = "\n".join(lines[1:-1]).strip()
            
            result = json.loads(text)
            return result

        except Exception as e:
            print(f"Error calling live Gemini API: {e}. Falling back to mock simulation.")
            return self._mock_analyze(image_input)

    def _mock_analyze(self, image_input) -> dict:
        # Check if it looks like a fake/blurry or off-topic mock test
        # We can simulate different types of responses based on simple heuristics or random selection
        # If no image or if we want to simulate some variations:
        
        # Let's mock a valid waste classification:
        classifications = ["plastic", "e-waste", "mixed"]
        chosen = random.choice(classifications)
        
        if chosen == "plastic":
            return {
                "is_valid": True,
                "rejection_reason": "",
                "classification": "plastic",
                "scrap_value": float(random.randint(40, 120)),
                "split": {"plastic": 80, "mixed": 20},
                "upcycling_suggestion": "Cut plastic bottles in half to create cute self-watering plant pots."
            }
        elif chosen == "e-waste":
            return {
                "is_valid": True,
                "rejection_reason": "",
                "classification": "e-waste",
                "scrap_value": float(random.randint(150, 450)),
                "split": {"e-waste": 90, "metal": 10},
                "upcycling_suggestion": "Extract circuit copper for wire sculptures or donate to certified green e-dismantlers."
            }
        else:
            return {
                "is_valid": True,
                "rejection_reason": "",
                "classification": "mixed",
                "scrap_value": float(random.randint(50, 200)),
                "split": {"plastic": 40, "metal": 30, "paper": 30},
                "upcycling_suggestion": "Sort plastic containers for kitchen spice storage and use scrap paper for papier-mache."
            }


class LogisticsMCPServer:
    def __init__(self):
        # Simulated list of courier partners
        self.couriers = ["Atero", "Hulladek", "DHL", "Blue Dart", "DTDC", "India Post"]

    def ping_test_couriers(self) -> dict:
        """
        Simulates active network check of logistics carriers.
        Returns a dict of courier -> status (True = Online, False = Offline)
        """
        # Ensure we always have some online couriers
        status = {}
        for c in self.couriers:
            # Most couriers are online, DTDC might be offline occasionally
            status[c] = random.choice([True, True, True, False])
        return status

    def request_pickup(self, pincode: str, weight: float) -> dict:
        """
        Simulates arranging a pickup.
        """
        # Determine if remote area (e.g. if pincode is remote, or randomly chosen)
        # Standard rural / remote check: if starts with a specific pattern or odd pincode
        # Let's say if the pincode ends with "0" or "9" or starts with "7" or "8", we simulate a remote area fallback
        is_remote = False
        if pincode:
            try:
                # remote pincode heuristic: if ends with 9 or 0
                if pincode.strip()[-1] in ['9', '0']:
                    is_remote = True
            except:
                pass
        
        if is_remote:
            return {
                "success": False,
                "error": "No direct courier pickup available in this rural pincode.",
                "fallback_instruction": "Automatic pickup is not available in your area. Drop waste at nearby Post Office e-waste bin",
                "shipping_label": "Atero Recycling Plant, Hyderabad - 500051",
                "hub_branch": "Proddatur Branch"
            }
        else:
            partner = random.choice(["DHL", "Blue Dart", "DTDC", "Atero"])
            return {
                "success": True,
                "partner": partner,
                "estimated_pickup_time": "Tomorrow, 10:00 AM - 2:00 PM",
                "tracking_number": f"TH-{random.randint(100000, 999999)}"
            }


class RewardsMCPServer:
    def __init__(self):
        # Predefined list of mock coupons
        self.coupons = {
            "India": {
                "Bronze": ["AMZ-IN-5", "SWIGGY-10", "MYNTRA-5"],
                "Silver": ["FLIPKART-15", "ZOMATO-20", "AMZ-IN-15"],
                "Gold": ["ZOMATO-MEGA-30", "ECO-AMZ-200-BONUS"]
            },
            "Global": {
                "Bronze": ["AMZ-US-5", "UBEREATS-10", "STARBUCKS-5"],
                "Silver": ["AMZ-US-15", "EBAY-20", "MCDONALDS-15"],
                "Gold": ["UBEREATS-MEGA-30", "ECO-AMZ-30-BONUS"]
            }
        }

    def get_tier_coupons(self, region: str, tier: str) -> list:
        region_key = "India" if region == "India" else "Global"
        return self.coupons[region_key].get(tier, ["ECO-WELCOME-5"])

    def generate_coupon(self, region: str, tier: str, category: str) -> str:
        """
        Generates a specific coupon code based on user selection.
        """
        region_key = "India" if region == "India" else "Global"
        coupons = self.coupons[region_key].get(tier, ["ECO-5"])
        
        # Filter based on category (food vs shopping)
        food_keywords = ["SWIGGY", "ZOMATO", "UBEREATS", "STARBUCKS", "MCDONALDS"]
        shopping_keywords = ["AMZ", "MYNTRA", "FLIPKART", "EBAY"]
        
        filtered = []
        for c in coupons:
            is_food = any(k in c for k in food_keywords)
            is_shopping = any(k in c for k in shopping_keywords)
            
            if category == "food" and is_food:
                filtered.append(c)
            elif category == "shopping" and is_shopping:
                filtered.append(c)
                
        if not filtered:
            filtered = coupons
            
        return random.choice(filtered)
