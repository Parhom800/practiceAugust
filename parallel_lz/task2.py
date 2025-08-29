from multiprocessing import Process, Lock
import random
import string
import time

def write_symbols(lock, filename, process_id):
    with lock:  # блокировка для синхронизации
        with open(filename, "a") as f:
            text = ''.join(random.choice(string.ascii_letters) for _ in range(50))
            f.write(f"Процесс {process_id}: {text}\n")
            time.sleep(0.5)  # имитация нагрузки

if __name__ == "__main__":
    lock = Lock()
    filename = "shared_file.txt"

    processes = []
    for i in range(5): 
        p = Process(target=write_symbols, args=(lock, filename, i))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("Запись завершена. Результаты в shared_file.txt")
