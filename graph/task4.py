# Imagine an island archipelago that consists of several disconnected islands. Within the islands, the pair of cities 
# are connected through a unique highway. You can assume that you can reach every city from a city within the island. There can be multiple unique roads between cities. You are given two text files.

# Task 4: Given the list of City objects, write a function that would return the population of each island in the island archipelago. Note that this function would require you to find the population of each connected component in the graph. 

from task2 import Graph

def island_populations(cities):
    visited = set()
    populations = []

    def dfs(city):
        visited.add(city)
        total = city._population
        for neighbor in city._neighbors:
            if neighbor not in visited:
                total += dfs(neighbor)
        return total

    for city in cities:
        if city not in visited:
            populations.append(dfs(city))

    return populations


if __name__ == "__main__":
    archipelago = Graph()
    archipelago.read_cities("./city_population.txt")
    archipelago.read_highways("./road_network.txt")

    city_list = archipelago.get_cities()
    print(island_populations(city_list))