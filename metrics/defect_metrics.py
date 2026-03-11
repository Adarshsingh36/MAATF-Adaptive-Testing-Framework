class DefectMetrics:

    def fault_detection_percentage(self, detected, total):

        if total == 0:
            return 0

        return detected / total


    def defect_removal_efficiency(self, detected, residual):

        total = detected + residual

        if total == 0:
            return 0

        return detected / total
    