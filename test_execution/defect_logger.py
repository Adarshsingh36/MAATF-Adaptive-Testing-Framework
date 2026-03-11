import time


class DefectLogger:

    def __init__(self):

        self.defects = []


    def log(self, module):

        record = {

            "module": module,
            "timestamp": time.time()

        }

        self.defects.append(record)


    def total_defects(self):

        return len(self.defects)


    def show(self):

        print("\n===== DEFECT LOG =====")

        for d in self.defects:

            print(d)

        print("======================\n")