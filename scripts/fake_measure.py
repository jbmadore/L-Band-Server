import time, sys

with open("data/fake_run.txt", "w") as f:
    for i in range(10):
        f.write(f"{i},{time.time()}\n")
        f.flush()
        print(f"line {i}", flush=True)
        time.sleep(1)
