class ResourceManager:

    def __init__(self, time_budget=60):

        self.time_budget = time_budget
        self.time_used = 0


    def can_execute(self, cost):

        if self.time_used + cost <= self.time_budget:
            return True

        return False


    def consume(self, cost):

        self.time_used += cost


    def remaining_budget(self):

        return self.time_budget - self.time_used