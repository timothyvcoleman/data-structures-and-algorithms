# Imagine an island archipelago that consists of several disconnected islands. Within the islands, the pair of cities are connected through a unique highway. You can assume that you can reach every city from a city within the island. There can be multiple unique roads between cities. You are given two text files.

# Task 3: Given the list of City objects, write a function to return the number of islands in the archipelago. Note that this function would require finding the number of connected components in the graph. 

from task2 import Graph

def count_islands(cities):
    visited = set()
    island_count = 0

    def dfs(city):
        visited.add(city)
        for neighbor in city._neighbors:
            if neighbor not in visited:
                dfs(neighbor)

    for city in cities:
        if city not in visited:
            island_count += 1
            dfs(city)

    return island_count


if __name__ == "__main__":
    archipelago = Graph()
    archipelago.read_cities("./city_population.txt")
    archipelago.read_highways("./road_network.txt")

    city_list = archipelago.get_cities()
    print(len(city_list))               # 925
    print(count_islands(city_list))