class Graph:
    def __init__(self):
        self.island_num = 0
        self.pop = 0
        self.adjacency_pairs = {}
        self.visited = set()

    def insert_highway(self, highway):
        if highway.start in self.adjacency_pairs:
            self.adjacency_pairs[highway.start].append(highway.end)
        else:
            self.adjacency_pairs[highway.start] = [highway.end]
        
        if highway.end in self.adjacency_pairs:
            self.adjacency_pairs[highway.end].append(highway.start)
        else:
            self.adjacency_pairs[highway.end] = [highway.start]

    def count(self):
        for keys in self.adjacency_pairs.keys():
            if keys not in self.visited:
                self.island_num += 1
                self.dfs(keys)

    def dfs(self, city):
        self.visited.add(city)
        for neighbor in self.adjacency_pairs[city]:
            if neighbor not in self.visited:
                self.dfs(neighbor)

    def read_cities(self, path_to_file):
            with open(path_to_file) as file:
                for line in file:
                    new_line = line.split(':')
                    city = new_line[0].strip()
                    pop = new_line[1].strip()
                    if city not in self.adjacency_pairs:
                        self.visited.add(city)
                        self.island_num += 1
                        self.pop += int(pop)

    def read_highways(self, path_to_file):
        with open(path_to_file) as file:
            for line in file:
                new_line = line.split(':')
                start = new_line[0].strip()
                end = new_line[1].strip()
                highway = Highway(start, end)
                self.insert_highway(highway)

    def population(self):
        return self.pop

    def island_count(self):
        return self.island_num

    def highways(self, city):
        return len(self.adjacency_pairs[city])

class Highway:
    def __init__(self, start, end):
        self.start = start
        self.end = end
