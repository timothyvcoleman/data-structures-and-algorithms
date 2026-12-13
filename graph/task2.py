# Imagine an island archipelago that consists of several disconnected islands. Within the islands, the pair of cities 
# are connected through a unique highway. You can assume that you can reach every city from a city within the island. 
# There can be multiple unique roads between cities. You are given two text files.

# Task 2: Read the text file and construct a graph of cities. Use the objects of a class City to model a city and the 
# graph. Note that conceptually, this is similar to the adjacency list representation of the graph. 

from task1 import City

class Graph:
    def __init__(self):
        self.island_num = 0
        self.cities = {}

    def insert_highway(self, start_name, end_name):
        if start_name in self.cities and end_name in self.cities:
            city_a = self.cities[start_name]
            city_b = self.cities[end_name]
            if city_b not in city_a._neighbors:
                city_a._neighbors.append(city_b)
            if city_a not in city_b._neighbors:
                city_b._neighbors.append(city_a)

    def read_cities(self, path_to_file):
        with open(path_to_file) as file:
            for line in file:
                if line.strip():
                    new_line = line.split(':')
                    name = new_line[0].strip()
                    pop = int(new_line[1].strip())
                    if name not in self.cities:
                        self.cities[name] = City(name, pop, [])

    def read_highways(self, path_to_file):
        with open(path_to_file) as file:
            for line in file:
                if line.strip():
                    new_line = line.split(':')
                    start = new_line[0].strip()
                    end = new_line[1].strip()
                    self.insert_highway(start, end)

    def get_cities(self):
        return list(self.cities.values())


if __name__ == "__main__":
    archipelago = Graph()
    archipelago.read_cities("./city_population.txt")
    archipelago.read_highways("./road_network.txt")

    city_list = archipelago.get_cities()
    print(len(city_list))