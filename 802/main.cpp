#include <queue>
#include <stack>
#include <vector>
#include <cstdio>
using namespace std;


class Solution {
public:
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int n = graph.size();
        vector<int> inorder(n,0);
        vector<vector<int>> adj(n);
        for(int i= 0 ; i < n;i++){
            for (int& node : graph[i]){
                inorder[i]++; // need to get this in head
                adj[node].push_back(i);
            }
        }

        queue<int> q;
        vector<int> safeNodes;
        vector<bool> isSafe(n);
        for (int i = 0 ; i < n ;i++ ){
            if(inorder[i] == 0) q.push(i);
        }

        while (!q.empty()){
            int curr = q.front();
            q.pop();
            isSafe[curr]= true;
            for (int& node:adj[curr]){
                inorder[node]--;
                if (inorder[node]==0)
                    q.push(node);
            }
        }

        int index = 0;

        for (bool safe:isSafe){
            if (safe) safeNodes.push_back(index);
            index++;
        }


        return safeNodes;
    }
};

int main(){
    Solution sol;
    vector<vector<int>> graph = {{1,2},{2,3},{5},{0},{5},{},{}};
    vector<int> nodes = sol.eventualSafeNodes(graph);
    for(int node:nodes){
        printf("%d\n",node);
    }
}

