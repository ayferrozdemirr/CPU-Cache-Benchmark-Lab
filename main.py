import time
import random


def run_benchmark():
    # Cache miss etkisini net görebilmek için büyük bir dizi (array) oluşturuyoruz
    ARRAY_SIZE = 10_000_000
    print(self_generating_msg := f"Oluşturuluyor: {ARRAY_SIZE:,} elemanlı dizi...")

    # Bellekte ardışık yer kaplaması için bir liste oluşturuyoruz
    data_array = list(range(ARRAY_SIZE))

    # Rastgele erişim için indeksleri önceden karıştırıyoruz
    # (Ölçüm esnasında random fonksiyonunun yük oluşturmaması için)
    random_indices = list(range(ARRAY_SIZE))
    random.shuffle(random_indices)

    print("Benchmark başlıyor...\n")

    # --- 1. Sıralı Erişim (Sequential Access) ---
    start_time = time.time()
    total = 0
    for i in range(ARRAY_SIZE):
        total += data_array[i]
    sequential_time = time.time() - start_time

    # --- 2. Rastgele Erişim (Random Access) ---
    start_time = time.time()
    total = 0
    for idx in random_indices:
        total += data_array[idx]
    random_time = time.time() - start_time

    # --- Çıktıları Yazdırma ---
    print(f"Sequential access time: {sequential_time:.2f}s")
    print(f"Random access time: {random_time:.2f}s")

    if random_time > sequential_time:
        print("Random access is slower because of cache misses.")
    else:
        print("Benchmark complete.")


if __name__ == "__main__":
    run_benchmark()