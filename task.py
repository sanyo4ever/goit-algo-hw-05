class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        """Remove key-value pair from the table if it exists."""
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]
        if bucket is None:
            return False

        for idx, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(idx)
                # Reset to empty list to keep structure consistent.
                if len(bucket) == 0:
                    self.table[key_hash] = []
                return True
        return False


def binary_search_with_upper_bound(sorted_arr, target):
    """
    Iterative binary search returning (iterations, upper_bound).

    upper_bound: smallest element >= target or None if every element < target.
    """
    left, right = 0, len(sorted_arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        mid_val = sorted_arr[mid]

        if mid_val >= target:
            upper_bound = mid_val
            right = mid - 1
        else:
            left = mid + 1

    return iterations, upper_bound


# --- Алгоритми пошуку підрядка ---
def boyer_moore_search(text, pattern):
    if pattern == "":
        return 0

    last = {}
    for i, ch in enumerate(pattern):
        last[ch] = i

    m, n = len(pattern), len(text)
    i = m - 1  # index in text

    while i < n:
        j = m - 1  # index in pattern
        k = i
        while j >= 0 and text[k] == pattern[j]:
            k -= 1
            j -= 1
        if j < 0:
            return k + 1  # match found
        else:
            i += max(1, j - last.get(text[k], -1))
    return -1


def kmp_search(text, pattern):
    if pattern == "":
        return 0

    # Build longest prefix-suffix table
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    i = j = 0  # indices for text, pattern
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


def rabin_karp_search(text, pattern, base=256, mod=101):
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    if m > n:
        return -1

    # Precompute (base^(m-1)) % mod
    h = pow(base, m - 1, mod)

    p_hash = 0
    t_hash = 0
    for i in range(m):
        p_hash = (base * p_hash + ord(pattern[i])) % mod
        t_hash = (base * t_hash + ord(text[i])) % mod

    for i in range(n - m + 1):
        if p_hash == t_hash:
            if text[i : i + m] == pattern:
                return i
        if i < n - m:
            t_hash = (base * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % mod
            if t_hash < 0:
                t_hash += mod
    return -1


def load_text(path):
    """Load text using UTF-8 with fallback to cp1251 and ignoring errors."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        with open(path, "r", encoding="cp1251", errors="ignore") as f:
            return f.read()


def measure_algorithms(text, patterns, repeat=5):
    from timeit import timeit

    algos = {
        "Boyer-Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search,
    }

    results = {}
    for name, func in algos.items():
        alg_times = []
        for pattern in patterns:
            t = timeit(lambda: func(text, pattern), number=repeat)
            alg_times.append(t)
        results[name] = alg_times
    return results


def summarize_fastest(results):
    fastest = {}
    for text_name, algo_results in results.items():
        # average time across provided patterns
        averages = {
            algo: sum(times) / len(times) for algo, times in algo_results.items()
        }
        fastest_algo = min(averages, key=averages.get)
        fastest[text_name] = (fastest_algo, averages)
    return fastest

if __name__ == "__main__":
    # Демонстрація завдання 1
    H = HashTable(5)
    H.insert("apple", 10)
    H.insert("orange", 20)
    H.insert("banana", 30)
    print("HashTable before delete:", H.table)
    H.delete("orange")
    print("HashTable after delete :", H.table)

    # Демонстрація завдання 2
    arr = [0.5, 1.1, 2.3, 4.8, 5.0, 8.9]
    iterations, upper = binary_search_with_upper_bound(arr, 4.0)
    print("Binary search iterations:", iterations, "upper_bound:", upper)

    # Завдання 3: порівняння алгоритмів пошуку підрядка
    text1_path = "/Users/alexshostak/Desktop/GitHub/goit-algo-hw-05/стаття 1.txt"
    text2_path = "/Users/alexshostak/Desktop/GitHub/goit-algo-hw-05/стаття 2 (1).txt"

    text1 = load_text(text1_path)
    text2 = load_text(text2_path)

    existing_sub_1 = text1[:20]
    existing_sub_2 = text2[:20]
    fake_sub = "вигаданий_підрядок_123"

    patterns1 = [existing_sub_1, fake_sub]
    patterns2 = [existing_sub_2, fake_sub]

    results = {
        "text1": measure_algorithms(text1, patterns1),
        "text2": measure_algorithms(text2, patterns2),
    }

    fastest = summarize_fastest(results)

    print("\n=== Результати для статті 1 ===")
    for algo, times in results["text1"].items():
        print(f"{algo}: існуючий={times[0]:.6f}s, вигаданий={times[1]:.6f}s")

    print("\n=== Результати для статті 2 ===")
    for algo, times in results["text2"].items():
        print(f"{algo}: існуючий={times[0]:.6f}s, вигаданий={times[1]:.6f}s")

    print("\n=== Найшвидші алгоритми ===")
    for text_name, (algo, averages) in fastest.items():
        print(f"{text_name}: {algo} (середній час {averages[algo]:.6f}s)")
