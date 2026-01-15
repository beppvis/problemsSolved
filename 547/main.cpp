#include <cstdio>
#include <queue>
#include <vector>
using namespace std;

class Solution {
private:
   void bfs(int n, vector<vector<int>>& adjMatrix,vector<bool>& visited,int& provinceCount){
        queue<int> q;
        for(int src = 1;src < n; src++){
            if (visited[src]) continue;
            q.push(src);
            while (!q.empty()){
                int curr = q.front();
                q.pop();
                int vertex(1);
                for (int isConnected :adjMatrix[curr]){
                    if(vertex == curr) continue;
                    if (visited[vertex]) continue; 
                    if (isConnected == 0) continue;
                    q.push(vertex);
                    visited[vertex] = true;
                    provinceCount --;
                    printf("Curr : %d\n",curr);
                    printf("Vert : %d\n",vertex);
                    vertex++;
                }
            }
        }
    }
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int n =  isConnected.size();
        vector<bool> visited(n,false);
        int out = n;
        bfs(n,isConnected,visited,out);
        return out;
    }
};

