import os
import sys

# Ensure core modules can be imported
sys.path.append(os.path.dirname(__file__))

from core.engine import SecSentryOrchestrator

if __name__ == "__main__":
    target_project = "/Users/jixiaokui/Documents/projects/MyProjectInGithub/DemoArkTS"
    print(f"--- Starting SecSentry Audit on {target_project} ---")
    orchestrator = SecSentryOrchestrator(target_project)
    orchestrator.run_daily_audit()
    print("--- Audit Completed ---")
