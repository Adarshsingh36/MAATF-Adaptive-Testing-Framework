import random


class WhiteBoxEngine:

    def __init__(self):

        pass


    def execute(self, module, current_coverage):

        # simulate coverage improvement
        improvement = random.uniform(0.01, 0.10)

        new_coverage = min(1.0, current_coverage + improvement)

        return new_coverage