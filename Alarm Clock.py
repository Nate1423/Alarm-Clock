import time
import platform

# For Windows beep
if platform.system() == "Windows":
    import winsound

def ring_alarm():
    print("\nTime's up! Alarm ringing!")
    for _ in range(5):  # Ring 5 times
        if platform.system() == "Windows":
            winsound.Beep(1000, 1000)  # frequency 1000Hz, duration 1 sec
        else:
            print("\a")  # Terminal beep for Mac/Linux
        time.sleep(1)

def countdown_timer():
    print("Set the countdown timer:")
    hours = int(input("Hours: "))
    minutes = int(input("Minutes: "))
    seconds = int(input("Seconds: "))
    
    total_seconds = hours*3600 + minutes*60 + seconds
    
    while total_seconds >= 0:
        hrs, rem = divmod(total_seconds, 3600)
        mins, secs = divmod(rem, 60)
        print(f"{hrs:02d}:{mins:02d}:{secs:02d}")  # prints on new line
        time.sleep(1)
        total_seconds -= 1
    
    ring_alarm()

if __name__ == "__main__":
    countdown_timer()

