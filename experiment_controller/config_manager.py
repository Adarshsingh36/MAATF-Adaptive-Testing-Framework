class ConfigManager:

    def __init__(self):

        self.config = {

            "validation_mode": "time-aware",

            "risk_threshold_high": 0.7,
            "risk_threshold_medium": 0.4,

            "default_strategy": "risk_based",

            "test_budget_percent": [0.1, 0.2, 0.3, 0.4],

            "execution_time_budget": [10, 30, 60],

            "enable_retraining": True,

        }


    def get(self, key):

        return self.config.get(key)


    def set(self, key, value):

        self.config[key] = value


    def show_config(self):

        print("\n===== EXPERIMENT CONFIGURATION =====")

        for k, v in self.config.items():

            print(f"{k}: {v}")

        print("====================================\n")