import asyncio
import random

async def read_file(file_id):
    delay = random.uniform(0.1, 5)
    print(f"Начало чтения файла {file_id}, задержка {round(delay, 2)} сек.")
    await asyncio.sleep(delay)
    print(f"Файл {file_id} прочитан за {round(delay, 2)} сек.")

async def main():
    tasks = [read_file(i) for i in range(1, 6)]  
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())
