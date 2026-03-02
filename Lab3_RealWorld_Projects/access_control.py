STUDENT_ID = "TUPM-25-0014"

SEED_NUM=int(STUDENT_ID[-1])
FAVORITE_ARTIST = "BRUNO MARS"
CONTROL_NUM = max(1, SEED_NUM)

access_level = CONTROL_NUM * 3 + len(FAVORITE_ARTIST)
threshold = CONTROL_NUM * 5

def compute_access_level(control):
    access_level = control * 3 + len(FAVORITE_ARTIST)
    return access_level

def audit_log(func):
    print("Authorization Started")
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    print("Authorization Completed")
    return wrapper

@audit_log
def validate_access_level(level):
    if level == threshold:
        access = "ACCESS GRANTED"
    else:
        access = "ACCESS DENIED"
    return access

