class CoverageTracker:

    def __init__(self):

        self.coverage = {}


    def update(self, module, value):

        self.coverage[module] = value


    def get(self, module):

        return self.coverage.get(module, 0)


    def summary(self):

        print("\n===== COVERAGE SUMMARY =====")

        for module, cov in self.coverage.items():

            print(f"{module}: {round(cov,2)}")

        print("============================\n")