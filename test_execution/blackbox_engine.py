import random


class BlackBoxEngine:

    def __init__(self, detection_probability=0.6):

        self.detection_probability = detection_probability


    def run_test(self, module):

        # simulate whether defect is detected
        found = random.random() < self.detection_probability

        result = {
            "module": module,
            "defect_detected": found
        }

        return result