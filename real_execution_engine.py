# real_execution_engine.py

import subprocess
import time


class RealExecutionEngine:

    def __init__(self):
        print("\n[Real Test Execution Engine Initialized]\n")

    def run_tests(self, project_path):

        print("===== REAL TEST EXECUTION =====")

        start_time = time.time()

        try:
            result = subprocess.run(
                ["pytest", project_path],
                capture_output=True,
                text=True
            )

            duration = time.time() - start_time

            print(result.stdout)

            print("\nExecution time:", round(duration, 2), "seconds")

            return {
                "status": "completed",
                "duration": duration
            }

        except Exception as e:

            print("Real execution failed:", e)

            return {
                "status": "failed"
            }
    def run_tests_with_budget(self, project_path, time_budget):
        start = time.time()

        process = subprocess.Popen(
            ["pytest", project_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        while process.poll() is None:
            if time.time() - start > time_budget:
                process.terminate()
                print("Time budget exceeded — stopping tests.")
                break

        print(f"Real testing executed for {time_budget} seconds.")