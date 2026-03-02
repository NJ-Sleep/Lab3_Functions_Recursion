STUDENT_ID = "TUPM-25-0014"

SEED_NUM=int(STUDENT_ID[-1])
CONTROL_NUM = max(1, SEED_NUM)
FAVORITE_ARTIST = "BRUNO MARS"
limit = CONTROL_NUM + len(FAVORITE_ARTIST)

def monitor(func):
    print("Processing started")
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    print("Processing Completed")
    return wrapper

def authorization(func):
    print("Authorization started")
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    print("Authorization Completed")
    return wrapper
    
@authorization
def signal_shutdown(power):
    signal_strength = power - 1
    recursions = 0
    recursions += 1
    if signal_strength == 0:
        return recursions
    else:
        return signal_shutdown(signal_strength)

@monitor
def play_count_stream(limit):
    for i in range(limit):
        if i % 2 == 0:
            if i == 0:
                continue
            else:
                yield i**2
                

