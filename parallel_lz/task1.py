import threading
import random
import time

NUM_THREADS = 10
NUM_NUMBERS = 100

def random_numbers(filename): 
    with open(filename, "w") as f:
        for _ in range(NUM_NUMBERS):
            f.write(str(random.randint(1, 1000)) + "\n")

def without_threads():
    start = time.time()
    for i in range(NUM_THREADS):
        random_numbers(f"file_no_thread_{i}.txt")
    print("Без потоков:", round(time.time() - start, 3), "сек.")

def with_threads():
    start = time.time()
    threads = []
    for i in range(NUM_THREADS):
        t = threading.Thread(target=random_numbers, args=(f"file_thread_{i}.txt",))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("С потоками:", round(time.time() - start, 3), "сек.")

if __name__ == "__main__":
    without_threads()
    with_threads()
