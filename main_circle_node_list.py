class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node
            new_node.next = self.head

        self.size += 1

    def remove(self, prev, current):
        # якщо один елемент
        if self.size == 1:
            self.head = None
        else:
            prev.next = current.next
            if current == self.head:
                self.head = current.next
        self.size -= 1


def get_winners(circle, N, step):
    winners = []

    if circle.head is None:
        return winners

    current = circle.head
    prev = None

    while len(winners) < N and circle.size > 0:

        # рахуємо step-1 разів
        for _ in range(step - 1):
            prev = current
            current = current.next

        # додаємо переможця
        winners.append(current.data)

        # видаляємо його з кола
        circle.remove(prev, current)

        # переходимо до наступного
        current = prev.next if circle.size > 0 else None

    return winners


# -------------------------------
# ДАНІ для перевірки коду
# -------------------------------

people_names = ["Аня", "Богдан", "Віка", "Денис", "Іра"]
prizes_names = ["Телефон", "Книга", "Шоколад"]

N = 4
K = 3
t = 3

people = CircularList()
for p in people_names:
    people.append(p)

prizes = CircularList()
for pr in prizes_names:
    prizes.append(pr)

# отримуємо переможців і призи
people_winners = get_winners(people, N, K)
prize_winners = get_winners(prizes, N, t)

# формуємо результат
result = dict(zip(people_winners, prize_winners))

print(result)