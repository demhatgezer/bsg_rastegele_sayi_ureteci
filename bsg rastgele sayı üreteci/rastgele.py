def collatz_sequence(n: int) -> list[int]:
    """
    Verilen n sayısından Collatz dizisini üretir
    """
    if n <= 0:
        raise ValueError("Başlangıç sayısı pozitif olmalı")

    sequence = [n]

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)

    return sequence


class CollatzRNG:
    def __init__(self, seed: int):
        self.sequence = collatz_sequence(seed)
        self.index = 0

    def next_int(self) -> int:
        """
        Collatz dizisindeki sıradaki sayıyı döndürür
        """
        value = self.sequence[self.index]
        self.index = (self.index + 1) % len(self.sequence)
        return value

    def randrange(self, low: int, high: int) -> int:
        """
        [low, high] aralığında rastgele tam sayı üretir
        """
        if low > high:
            raise ValueError("Alt sınır üst sınırdan büyük olamaz")

        span = high - low + 1
        return low + (self.next_int() % span)

    def random(self) -> float:
        """
        0 – 1 arası ondalıklı sayı üretir
        """
        return self.next_int() / max(self.sequence)


if __name__ == "__main__":
    print("=== Collatz Tabanlı Rastgele Sayı Üreteci ===\n")

    seed = int(input("Başlangıç (seed) sayısını gir: "))
    rng = CollatzRNG(seed)

    print("\nOluşturulan Collatz Dizisi:")
    print(rng.sequence)

    print("\n1 – 100 arası üretilen sayılar:")
    for _ in range(5):
        print(rng.randrange(1, 100))

    print("\n0 – 1 arası ondalıklı sayılar:")
    for _ in range(3):
        print(rng.random())
