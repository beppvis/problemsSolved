#include <cstdio>
#include <map>
#include <queue>
#include <vector>
using namespace std;

class Solution {
public:
    vector<vector<int>> allPathsSourceTarget(vector<vector<int>>& graph) {
        int src = 0;
        int n = graph.size();
        int des = n-1;
        vector<int> st;
        vector<vector<int>> path(n);
        vector<vector<int>> out;
        st.push_back(src);
        int ind = 0;
        while (!st.empty()){
            int curr = st.back();
            st.pop_back();
            vector<int>p = path.back();
            path.pop_back();
            for (int node : graph[curr]){
                st.push_back(node);
                path[node]=p;
                path[node].push_back(node);
                if (node == des){
                    out.push_back(st);
                    ind ++;
                }
            }
        }
        return out;
    }
};
