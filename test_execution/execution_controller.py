import random

from test_execution.blackbox_engine import BlackBoxEngine
from test_execution.whitebox_engine import WhiteBoxEngine
from test_execution.coverage_tracker import CoverageTracker
from test_execution.defect_logger import DefectLogger


class TestExecutionController:

    def __init__(self):

        self.blackbox = BlackBoxEngine()
        self.whitebox = WhiteBoxEngine()

        self.coverage_tracker = CoverageTracker()
        self.defect_logger = DefectLogger()


    def execute(self, ranked_modules):

        detected_modules = []

        for _, row in ranked_modules.iterrows():

            module = row["Module"]

            # simulate black-box test
            if self.blackbox.run_test(module):

                detected_modules.append(module)

                self.defect_logger.log(module)

            # simulate white-box coverage
            current_cov = self.coverage_tracker.get(module)

            new_cov = self.whitebox.execute(module, current_cov)

            self.coverage_tracker.update(module, new_cov)

        return detected_modules