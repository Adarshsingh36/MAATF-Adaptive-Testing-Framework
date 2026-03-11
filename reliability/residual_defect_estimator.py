class ResidualDefectEstimator:

    def estimate(self, total_expected, detected):

        residual = total_expected - detected

        if residual < 0:
            residual = 0

        return residual