class CostMetrics:

    def cost_efficiency(self, defects_found, modules_tested):

        if modules_tested == 0:
            return 0

        return defects_found / modules_tested


    def testing_cost(self, modules_tested, cost_per_module=1):

        return modules_tested * cost_per_module
    