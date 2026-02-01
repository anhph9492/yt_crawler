from fastapi import FastAPI
from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger
from route.yt_route import router as yt_router
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize scheduler
scheduler = BackgroundScheduler()

# Scheduled task that runs every day at 7 PM (19:00)
def scheduled_task_7pm():
    try:
        logger.info("⏰ Running scheduled task at 7 PM")
        # Add your scheduled task logic here
        # Example: fetch YouTube data, update cache, etc.
        logger.info("✅ Scheduled task executed at 7 PM")
    except Exception as e:
        logger.error(f"❌ Error in scheduled task (7 PM): {str(e)}", exc_info=True)

# Scheduled task that runs every day at 6 PM (18:00)
def scheduled_task_6pm():
    try:
        logger.info("⏰ Running scheduled task at 6 PM")
        # Add your scheduled task logic here
        # Example: fetch YouTube data, update cache, etc.
        logger.info("✅ Scheduled task executed at 6 PM")
    except Exception as e:
        logger.error(f"❌ Error in scheduled task (6 PM): {str(e)}", exc_info=True)

# Scheduled task that runs every 30 seconds (for testing)
def scheduled_task_30sec():
    try:
        logger.info("⏰ Running scheduled task every 30 seconds")
        # Add your testing logic here
        logger.info("✅ Scheduled task executed every 30 seconds")
    except Exception as e:
        logger.error(f"❌ Error in scheduled task (30 seconds): {str(e)}", exc_info=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("🚀 Starting scheduler...")
    scheduler.add_job(
        scheduled_task_7pm,
        CronTrigger(hour=19, minute=0),
        id="daily_7pm_job",
        name="Daily 7 PM Task",
        replace_existing=True
    )
    scheduler.add_job(
        scheduled_task_6pm,
        CronTrigger(hour=18, minute=0),
        id="daily_6pm_job",
        name="Daily 6 PM Task",
        replace_existing=True
    )
    scheduler.add_job(
        scheduled_task_30sec,
        IntervalTrigger(seconds=30),
        id="every_30sec_job",
        name="Every 30 Seconds Task",
        replace_existing=True
    )
    scheduler.start()
    logger.info("✅ Scheduler started")
    yield
    # Shutdown
    logger.info("🛑 Shutting down scheduler...")
    scheduler.shutdown()
    logger.info("✅ Scheduler stopped")

app = FastAPI(lifespan=lifespan)

app.include_router(yt_router, prefix="/yt")
