import access_control
import media_engine

STUDENT_ID = "TUPM-25-0014"
SEED_NUM=int(STUDENT_ID[-1])
CONTROL_NUM = max(1, SEED_NUM)

level = access_control.compute_access_level(CONTROL_NUM)
Access = access_control.validate_access_level(level)
signal = media_engine.signal_shutdown(CONTROL_NUM)
for value in media_engine.play_count_stream(CONTROL_NUM):
    print(value)

plays = []

print("=" * 40)
print(f"Access Level: {level}")
print(f"Access status: {Access}")
print(f"Total recursions of signal_shutdown: {signal}")
for value in media_engine.play_count_stream(CONTROL_NUM):
    plays.append(value)
    n = 0
    n += 1
    print(f"Play number {n} value: {value}")
print(f"Total plays: {len(plays)}")
print("=" * 40)