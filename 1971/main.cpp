#include <queue>
#include <vector>
using namespace std;

const int black=  1;
const int white=  0;
const int grey = -1;


class Solution {
public:
    bool validPath(int n, vector<vector<int>>& edges, int source, int destination) {
        vector<vector<int>> adj;
        adj.reserve(n);
        int color[n];
        if (n == 0)
            return false;
        for (int i = 0 ; i < n ; i ++){ // O(N*E)
            color[i] = white;
        }
            for (vector<int> edge:edges){
                if (adj[edge[0]].empty())
                    adj[edge[0]].push_back({});
                if (adj[edge[1]].empty())
                    adj[edge[1]].push_back({});
                adj[edge[0]].push_back(edge[1]);
                adj[edge[1]].push_back(edge[0]);
           }

        vector<int> visited;
        visited.push_back(source);
        color[source] = grey;
        while (!visited.empty()){
            int curr = visited.back();
            if (curr == destination)
                return true;
            color[curr] = black;
            visited.pop_back();
            for (int known:adj[curr]){
                if (color[known] == white){
                    visited.push_back(known);
                    color[known] = grey;
                }
            }
        }
        return false;
    }
};
