import timeit


def build_shift_table(pattern):
    table = {}
    length = len(pattern)

    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1

    table.setdefault(pattern[-1], length)

    return table


def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j

        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


def rabin_karp_search(text, pattern):
    d = 256
    q = 101

    n = len(text)
    m = len(pattern)

    if m > n:
        return -1

    pattern_hash = 0
    text_hash = 0
    h = 1

    for i in range(m - 1):
        h = (h * d) % q

    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % q
        text_hash = (d * text_hash + ord(text[i])) % q

    for i in range(n - m + 1):
        if pattern_hash == text_hash:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            text_hash = (
                d * (text_hash - ord(text[i]) * h) + ord(text[i + m])
            ) % q

            if text_hash < 0:
                text_hash += q

    return -1


def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def measure_time(algorithm, text, pattern):
    return timeit.timeit(
        lambda: algorithm(text, pattern),
        number=100
    )


def run_tests():
    article1 = read_file("article1.txt")
    article2 = read_file("article2.txt")

    test_data = {
        "Стаття 1": {
            "text": article1,
            "existing": "алгоритм",
            "fake": "вигаданийпідрядокякогонемає"
        },
        "Стаття 2": {
            "text": article2,
            "existing": "даних",
            "fake": "вигаданийпідрядокякогонемає"
        }
    }

    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search
    }

    for article_name, data in test_data.items():
        print(f"\n{article_name}")
        print("-" * 50)

        for substring_type in ["existing", "fake"]:
            if substring_type == "existing":
                print("\nІснуючий підрядок:")
            else:
                print("\nВигаданий підрядок:")

            results = {}

            for algo_name, algo_func in algorithms.items():
                elapsed_time = measure_time(
                    algo_func,
                    data["text"],
                    data[substring_type]
                )

                results[algo_name] = elapsed_time

                print(f"{algo_name}: {elapsed_time:.6f} секунд")

            fastest = min(results, key=results.get)
            print(f"Найшвидший алгоритм: {fastest}")


if __name__ == "__main__":
    run_tests()