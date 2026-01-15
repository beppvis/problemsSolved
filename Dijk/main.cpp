#include <cstdio>
#include <iostream>
#include <vector>
#include <queue>
#include <utility> // For std::pair
#include <limits>  // For std::numeric_limits

using namespace  std;
typedef long long ll ;


using pii = std::pair<ll, int>;

const int INF = std::numeric_limits<int>::max();

vector<ll> dijkstra(int V, const std::vector<std::vector<pii>>& adj, int src) {
   std::priority_queue<pii, std::vector<pii>, std::greater<pii>> pq;

   std::vector<ll> dist(V, INF);

    dist[src] = 0;
    pq.push({0, src}); 

    while (!pq.empty()) {
        ll d = pq.top().first;
        int u = pq.top().second;
        pq.pop();

       if (d > dist[u]) {
            continue;
        }

       for (const auto& edge : adj[u]) {
            int v = edge.first;
            ll weight = edge.second;

            if (dist[u] + weight < dist[v]) {
                dist[v] = dist[u] + weight;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}

int main() {
    int k,n,m;

    cin.tie(0)->sync_with_stdio(0);
    cin.exceptions(cin.failbit);

    cin >> n >> m >> k;
    int u,v;
    ll w;

    std::vector<std::vector<pii>> adj((n-1)+m+4);
    auto addEdge = [&](int u, int v, ll w) {
        adj[u].push_back({v, w});
        adj[v].push_back({u, w}); 
    };

    for (int i = 0 ; i < (n-1)+m ; i ++){
        cin >> u >> v >> w;
        addEdge(u, v, w);
    }


    vector<ll> distance;

    for (int i = 1 ; i <= k ; i++){
        distance = dijkstra((n-1)+m, adj, i);
        int j = 0;
        for (ll dst : distance){
            if (j > k) break;
            if (j !=0 )
                cout << dst << " "; 
            j++;
        }
        cout << endl;
    }

    return 0;
}
