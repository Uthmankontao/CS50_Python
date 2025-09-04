class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Capacity might be a positive value.")
        self.c = capacity
        self.s = 0

    def __str__(self):
        return f"{self.s*"🍪"}"
    
    def deposit(self, n):
        if self.s + n > self.c:
            raise ValueError("The max capacity is 12, you cannot add anymore.")
        self.s += n
    
    def withdraw(self, n):
        if self.s < n:
            raise ValueError("There aren't that many cookies in the jar.")
        self.s -= n
        print("Nom, nom, nom")

    @property
    def capacity(self):
        return self.c
    
    @property
    def size(self):
        return self.s



def main():
    cookie = Jar()
    print("Capacity:", cookie.capacity)
    cookie.deposit(12)
    print(cookie)
    cookie.withdraw(6)
    print(cookie)


if __name__ == "__main__":
    main()