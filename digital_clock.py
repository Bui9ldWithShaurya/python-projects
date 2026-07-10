import time

def digital_clock():
    while True:
        current_time=time.strftime("%H:%MM:%S")
        print("current Time:",current_time)
        time.sleep(1)

digital_clock()
