import heapq
from flask import Flask, render_template, request

app = Flask(__name__)

mp = {
    "Miyapur": 23, "JNTU college": 24, "Kphb Colony": 25, "Kukatpally": 26, "Dr Br Ambedhkar Balanagar": 27,
    "Moosapet": 28,
    "Bharat Nagar": 29, "Erragada": 30, "ESI Hospital": 31, "SR Nagar": 32, "Punjagutta": 33, "Irrummanzil": 34,
    "Khairtabad": 35, "Lakdikapul": 36, "Assembly": 37, "Nampally": 38, "Gandhi Bhavan": 39,
    "Osmania Medical College": 40,
    "Mg Bus Station": 41, "Malakpet": 42, "Newmarket": 43, "Musarambagh": 44, "Dilshuknagar": 45,
    "Chaitanyapuri": 46,
    "Victoria Memorial": 47, "LB Nagar": 48, "Nagole": 0, "Uppal": 1, "Stadium": 2, "Ngri": 3, "Habsiguda": 4,
    "Tarnaka": 5, "Mettuguda": 6, "Secunderabad East": 7, "Parade Ground": 8, "Paradise": 9, "Rasoolpura": 10,
    "Prakash Nagar": 11, "Begumpet": 12, "Ameerpet": 13, "Madhura Nagar": 14, "Yusufguda": 15,
    "Road No.5 Jubliee Hills": 16,
    "Jubliee Hills Checkpost": 17, "Peddamagudi": 18, "Madhapur": 19, "Durgamcheruvu": 20,
    "Hiteccity": 21, "Raidurg": 22,
    "Secunderabad West": 49, "Gandhi Hospital": 50, "Musheerabad": 51, "RTC-X-Roads": 52, "Chikkadpally": 53,
    "Narayanaguda": 54, "Sultan Bazar": 55
}

coloured_mp = {
    "Miyapur": "Red", "JNTU college": "Red", "Kphb Colony": "Red", "Kukatpally": "Red", "Dr Br Ambedhkar Balanagar": "Red",
    "Moosapet": "Red", "Bharat Nagar": "Red", "Erragada": "Red", "ESI Hospital": "Red", "SR Nagar": "Red", 
    "Punjagutta": "Red", "Irrummanzil": "Red","Khairtabad": "Red", "Lakdikapul": "Red", 
    "Assembly": "Red", "Nampally": "Red", "Gandhi Bhavan": "Red","Osmania Medical College": "Red", "Mg Bus Station": "Red", 
    "Malakpet": "Red", "Newmarket": "Red", "Musarambagh": "Red", "Dilshuknagar": "Red",
    "Chaitanyapuri": "Red", "Victoria Memorial": "Red", "LB Nagar": "Red",
    # Blue line
    "Nagole": "Blue", "Uppal": "Blue", "Stadium": "Blue", "Ngri": "Blue", "Habsiguda": "Blue",
    "Tarnaka": "Blue", "Mettuguda": "Blue", "Secunderabad East": "Blue", "Parade Ground": "Blue", "Paradise": "Blue", "Rasoolpura": "Blue",
    "Prakash Nagar": "Blue", "Begumpet": "Blue", "Ameerpet": "Blue", "Madhura Nagar": "Blue", "Yusufguda": "Blue",
    "Road No.5 Jubliee Hills": "Blue", "Jubliee Hills Checkpost": "Blue", "Peddamagudi": "Blue",
    "Madhapur": "Blue", "Durgamcheruvu": "Blue", "Hiteccity": "Blue", "Raidurg": "Blue",
    # Green line
    "Secunderabad West": "Green", "Gandhi Hospital": "Green", "Musheerabad": "Green", "RTC-X-Roads": "Green", "Chikkadpally": "Green",
    "Narayanaguda": "Green", "Sultan Bazar": "Green"
}

stations = sorted(mp.keys())

class Graph:
    def __init__(self, V):
        self.V = V
        self.graph = [[] for _ in range(V)]

    def addedge(self, x, y, wt):
        self.graph[x].append((y, wt))
        self.graph[y].append((x, wt))

    def shortest_path(self, src, dest, s, d):
        pq = [(0, src)]
        dist = [float('inf')] * self.V
        dist[src] = 0
        parent = [i for i in range(self.V)]

        while pq:
            dis, node = heapq.heappop(pq)

            if dist[node] < dis:
                continue

            for adj_node, edge_weight in self.graph[node]:
                if dist[adj_node] > dist[node] + edge_weight:
                    dist[adj_node] = dist[node] + edge_weight
                    heapq.heappush(pq, (dist[adj_node], adj_node))
                    parent[adj_node] = node

        path = []
        i = dest
        while parent[i] != i:
            path.append(i)
            i = parent[i]

        path.append(src)
        path.reverse()

        # print(f"It takes {dist[dest]} minutes to reach your destination {d}, from {s}.")
        return dist[dest], path


class GraphDistance:
    def __init__(self, V):
        self.V = V
        self.graph = [[] for _ in range(V)]

    def addedges(self, x, y, wt):
        self.graph[x].append((y, wt))
        self.graph[y].append((x, wt))

    def shortest_route(self, src, dest, s, d):
        pq = [(0, src)]
        dist = [float('inf')] * self.V
        dist[src] = 0

        while pq:
            dis, node = heapq.heappop(pq)

            if dist[node] < dis:
                continue

            for adj_node, edge_weight in self.graph[node]:
                if dist[adj_node] > dist[node] + edge_weight:
                    dist[adj_node] = dist[node] + edge_weight
                    heapq.heappush(pq, (dist[adj_node], adj_node))

        # print(f"The distance between {d} and {s} is approximately {int(dist[dest])} kms.")
        return int(dist[dest])


@app.route('/')
def home():
    return render_template('index.html', stations=stations)


@app.route('/result', methods=['POST'])
def result():
    g = Graph(56)

    g.addedge(0, 1, 2)
    g.addedge(1, 2, 2)
    g.addedge(2, 3, 2)
    g.addedge(3, 4, 2)
    g.addedge(4, 5, 3)
    g.addedge(5, 6, 2)
    g.addedge(6, 7, 3)
    g.addedge(7, 8, 3)
    g.addedge(8, 9, 2)
    g.addedge(9, 10, 2)
    g.addedge(10, 11, 2)
    g.addedge(11, 12, 2)
    g.addedge(12, 13, 2)
    g.addedge(13, 14, 2)
    g.addedge(14, 15, 3)
    g.addedge(15, 16, 2)
    g.addedge(16, 17, 3)
    g.addedge(17, 18, 2)
    g.addedge(18, 19, 2)
    g.addedge(19, 20, 3)
    g.addedge(20, 21, 2)
    g.addedge(21, 22, 2)

    g.addedge(23, 24, 3)
    g.addedge(24, 25, 3)
    g.addedge(25, 26, 3)
    g.addedge(26, 27, 2)
    g.addedge(27, 28, 2)
    g.addedge(28, 29, 2)
    g.addedge(29, 30, 2)
    g.addedge(30, 31, 2)
    g.addedge(31, 32, 2)
    g.addedge(32, 13, 2)
    g.addedge(13, 33, 2)
    g.addedge(33, 34, 3)
    g.addedge(34, 35, 3)
    g.addedge(35, 36, 3)
    g.addedge(36, 37, 2)
    g.addedge(37, 38, 2)
    g.addedge(38, 39, 2)
    g.addedge(39, 40, 2)
    g.addedge(40, 41, 2)
    g.addedge(41, 42, 2)
    g.addedge(42, 43, 2)
    g.addedge(43, 44, 2)
    g.addedge(44, 45, 3)
    g.addedge(45, 46, 2)
    g.addedge(46, 47, 2)
    g.addedge(47, 48, 2)
    g.addedge(8, 49, 2)
    g.addedge(49, 50, 2)
    g.addedge(50, 51, 2)
    g.addedge(51, 52, 5)
    g.addedge(52, 53, 2)
    g.addedge(53, 54, 5)
    g.addedge(54, 55, 2)
    g.addedge(55, 41, 2)

    pl = GraphDistance(56)

    pl.addedges(0, 1, 1.027)
    pl.addedges(1, 2, 1.082)
    pl.addedges(2, 3, 1.177)
    pl.addedges(3, 4, 1.142)
    pl.addedges(4, 5, 0.856)
    pl.addedges(5, 6, 1.327)
    pl.addedges(6, 7, 1.250)
    pl.addedges(7, 8, 1.856)
    pl.addedges(8, 9, 1.579)
    pl.addedges(9, 10, 1.193)
    pl.addedges(10, 11, 1.047)
    pl.addedges(11, 12, 1.137)
    pl.addedges(12, 13, 1.424)
    pl.addedges(13, 14, 1.574)
    pl.addedges(14, 15, 0.707)
    pl.addedges(15, 16, 1.39)
    pl.addedges(16, 17, 0.85)
    pl.addedges(17, 18, 1.247)
    pl.addedges(18, 19, 0.656)
    pl.addedges(19, 20, 1.188)
    pl.addedges(20, 21, 1.594)
    pl.addedges(21, 22, 0.833)

# redline
    pl.addedges(23, 24, 1.715)
    pl.addedges(24, 25, 1.485)
    pl.addedges(25, 26, 1.462)
    pl.addedges(26, 27, 1.447)
    pl.addedges(27, 28, 0.684)
    pl.addedges(28, 29, 0.997)
    pl.addedges(29, 30, 0.839)
    pl.addedges(30, 31, 1.209)
    pl.addedges(31, 32, 0.724)
    pl.addedges(32, 13, 0.739)
    pl.addedges(13, 33, 1.05)
    pl.addedges(33, 34, 1.02)
    pl.addedges(34, 35, 1.17)
    pl.addedges(35, 36, 1.10)
    pl.addedges(36, 37, 1)
    pl.addedges(37, 38, 0.66)
    pl.addedges(38, 39, 0.78)
    pl.addedges(39, 40, 0.99)
    pl.addedges(40, 41, 0.63)
    pl.addedges(41, 42, 0.91)
    pl.addedges(42, 43, 1.1)
    pl.addedges(43, 44, 1.01)
    pl.addedges(44, 45, 1.51)
    pl.addedges(45, 46, 1.08)
    pl.addedges(46, 47, 1.23)
    pl.addedges(47, 48, 1.43)

# Green line
    pl.addedges(8, 49, 2)
    pl.addedges(49, 50, 1)
    pl.addedges(50, 51, 0.6)
    pl.addedges(51, 52, 1.6)
    pl.addedges(52, 53, 1.5)
    pl.addedges(53, 54, 0.7)
    pl.addedges(54, 55, 1.1)
    pl.addedges(55, 41, 1.3)

    source = request.form['start']
    destination = request.form['end']

    if source == destination:
        return render_template('index.html', stations=stations,
                               error="Source and destination cannot be the same.")
    # source=input("Enter source: ")
    # destination=input("Destination: ")

    src = mp[source]
    dest = mp[destination]

    if source == 'Ameerpet' and coloured_mp[destination] =='Red' or destination == 'Ameerpet' and coloured_mp[source]=='Red':
        coloured_mp['Ameerpet']='Red'
    if source == 'Parade Ground' and coloured_mp[destination] =='Green' or destination == 'Parade Ground' and coloured_mp[source]=='Green':
        coloured_mp['Parade Ground']='Green'
    if source == 'Mg Bus Station' and coloured_mp[destination] =='Green' or destination == 'Mg Bus Station' and coloured_mp[source]=='Green':
        coloured_mp['Mg Bus Station']='Green'
        
    distance, path = g.shortest_path(src, dest, src, dest)
    route_distance = pl.shortest_route(src, dest, src, dest)

    fare = calculate_fare(route_distance)

    # Convert indices to station names
    reverse_map = {v: k for k, v in mp.items()}
    station_path = [reverse_map[p] for p in path]

    # print(station_path)
    # print(fare)
    switching_points=""

    if coloured_mp[source]==coloured_mp[destination]:
        switching_points= f"You have to travel only in {coloured_mp[source]} line, do not change at any station."
    if "Ameerpet" in station_path and "Parade Ground" in station_path:
        if coloured_mp[source]== 'Red' and coloured_mp[destination]=='Green' or coloured_mp[source]=='Green' and coloured_mp[destination]=='Red':
            if coloured_mp[source]=='Red':
               switching_points=f"""You have to change from {coloured_mp[source]} line to Blue line at Ameerpet & 
Blue line to {coloured_mp[destination]} line at Parade Ground station."""
            else:
                switching_points=f"""You have to change from {coloured_mp[source]} line to Blue line at Parade Ground &
Blue line to {coloured_mp[destination]} line at Ameerpet."""   
                       
    if "Ameerpet" in station_path:
        if coloured_mp[source]=='Red' and coloured_mp[destination]=='Blue' or coloured_mp[source]=='Blue' and coloured_mp[destination]=='Red':
            switching_points=f"You have to change from {coloured_mp[source]} line to {coloured_mp[destination]} line at Ameerpet station"
    if "Parade Ground" in station_path:
        if coloured_mp[source]=='Blue' and coloured_mp[destination]=='Green' or coloured_mp[source]=='Green' and coloured_mp[destination]=='Blue':
            switching_points=f"You have to change from {coloured_mp[source]} line to {coloured_mp[destination]} line at Parade Ground station"
    if "Mg Bus Station" in station_path:
        if coloured_mp[source]=='Red' and coloured_mp[destination]=='Green' or coloured_mp[source]=='Green' and coloured_mp[destination]=='Red':
            switching_points=f"You have to change from {coloured_mp[source]} line to {coloured_mp[destination]} line at MG Bus Station station"
   
    if "Mg Bus Station" in station_path and "Parade Ground" in station_path:
        if coloured_mp[source]=='Red' and coloured_mp[destination]=='Blue' or coloured_mp[source]=='Blue' and coloured_mp[destination]=='Red':
            if coloured_mp[source]=='Red':
                switching_points=f"""You have to change from Red line to Green line at MG Bus Station 
Next switch at Parade Ground stations from Green line to Blue line """
            else:
                switching_points=f"""Change at Parade Ground stations from Blue line to Green line.
Next switch at MG Bus Station from Green line to Red line."""
    if "Mg Bus Station" in station_path and "Ameerpet" in station_path:
        if coloured_mp[source] == 'Blue' and coloured_mp[destination] == 'Green' or coloured_mp[source] == 'Green' and coloured_mp[destination] == 'Blue':
            if coloured_mp[source]=='Blue':
                switching_points=f"""You have to change from Blue line to Red line at Ameerpet. 
Next switch at Mg Bus Station from Red line to Green line """
            else:
                switching_points=f"""Change at Mg Bus Station from Green line to Red line.
Next switch at Ameerpet from Red line to Blue line."""
    

    return render_template('result.html', source=source, destination=destination,
                           distance=distance, path=station_path, fare=fare, switching_points=switching_points)

    # return render_template('result.html', source=source, destination=destination, distance=distance, path=path, fare=fare)


def calculate_fare(distance):
    fare = 0
    y = distance

    if 0 <= y <= 2:
        fare = 12
    elif 2 < y <= 4:
        fare = 18
    elif 4 < y <= 6:
        fare = 30
    elif 6 < y <= 8:
        fare = 40
    elif 8 < y <= 10:
        fare = 50
    elif 10 < y <= 14:
        fare = 55
    elif 14 < y <= 18:
        fare = 60
    elif 18 < y <= 22:
        fare = 66
    elif 22 < y <= 25:
        fare = 70
    else:
        fare = 75

    # print(f"The fare for your trip is approximately {fare} (In Rs).")
    return fare


if __name__ == '__main__':
    app.run(debug=True)
    # result()