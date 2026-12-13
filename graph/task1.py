# Imagine an island archipelago that consists of several disconnected islands. Within the islands, the pair of cities
# are connected through a unique highway. You can assume that you can reach every city from a city within the island.
# There can be multiple unique roads between cities. You are given two text files.

# Task 1: Implement a class City that will include the following fields: name of the city, population of the city, a list of cities that are connected to this particular city. 

class City:
    def __init__(self, name, population, neighbors):
        self._name = name
        self._population = population
        self._neighbors = neighbors