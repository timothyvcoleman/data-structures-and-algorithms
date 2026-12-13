# Imagine an island archipelago that consists of several disconnected islands. Within the islands, the pair of cities are connected through a unique highway. You can assume that you can reach every city from a city within the island. There can be multiple unique roads between cities. You are given two text files.

# Task 5: Given two City objects, write a function that would return the minimum number of unique highways you can take to reach from one city to another. Note that this function requires you to find the distance, i.e., the number of unique highways between two cities.

from collections import deque
from task1 import City
from task2 import Graph

def min_highways(start_city, end_city):
    if start_city == end_city:
        return 0

    visited = {start_city}
    queue = deque([(start_city, 0)])

    while queue:
        current, distance = queue.popleft()
        for neighbor in current._neighbors:
            if neighbor == end_city:
                return distance + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return -1


if __name__ == "__main__":
    archipelago = Graph()
    archipelago.read_cities("./city_population.txt")
    archipelago.read_highways("./road_network.txt")

    ny = archipelago.cities["New York"]
    la = archipelago.cities["Los Angeles"]
    isolated = City("Atlantis", 500, [])

    print(min_highways(ny, la))        # 3
    print(min_highways(ny, ny))        # 0
    print(min_highways(ny, isolated))