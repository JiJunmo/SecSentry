from apscheduler.schedulers.background import BackgroundScheduler
from core.engine import SecSentryOrchestrator

def scheduled_job():
    print("[Scheduler] Triggering daily code fetch and audit task...")
    orchestrator = SecSentryOrchestrator("/path/to/target/project")
    orchestrator.run_daily_audit()

def start_scheduler():
    scheduler = BackgroundScheduler()
    # Schedule to run every day at 2:00 AM
    scheduler.add_job(scheduled_job, 'cron', hour=2, minute=0)
    scheduler.start()
    print("[Scheduler] APScheduler started. Daily audits are active.")
