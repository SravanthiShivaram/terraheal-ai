class SharedState:
    def __init__(self):
        self.user_language = "English"
        self.location = ""
        self.pincode = ""
        self.eco_bag_weight = 0.0
        self.recycling_days = 0
        self.service_type = ""  # "pickup" or "self-drop"
        self.reward_status = "Bronze"  # "Bronze", "Silver", "Gold"
        self.verification_status = "Pending"  # "Pending", "Verified"
        self.eco_bag_history = []  # List of items added
        self.unlocked_coupons = []  # List of rewards unlocked

    def add_to_bag(self, weight: float):
        self.eco_bag_weight += weight
        self.update_tier()

    def update_tier(self):
        if self.eco_bag_weight >= 15.0 and self.recycling_days >= 30:
            self.reward_status = "Gold"
        elif self.eco_bag_weight >= 5.0:
            self.reward_status = "Silver"
        else:
            self.reward_status = "Bronze"

    def reset(self):
        self.__init__()
