from re import S
import schedule
import time

from script import run_stock_job

from datetime import datetime, timedelta

def basicjob():
    print("job started at:", datetime.now())


schedule.every().minute.do(basicjob)

schedule.every().minute.do(run_stock_job)

while True:
    schedule.run_pending()
    time.sleep(1)