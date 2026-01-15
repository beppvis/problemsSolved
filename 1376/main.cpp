#include <queue>
#include <vector>
#include <cstdio>
using namespace std;



class Solution {
public:
    int numOfMinutes(int n, int headID, vector<int>& manager, vector<int>& informTime) {
        int maxTime = informTime[headID];
        vector<int> time(n);
        queue<int> q;
        q.push(headID);
        time[headID] = informTime[headID];
        // creating an adj list to make it go brr
        vector<vector<int>> manages(n);

        int index = 0;
        for(int man:manager){
            if (man != -1) 
                manages[man].push_back(index);
            index ++;
        }

        while (!q.empty()){
            int curr = q.front();
            q.pop();
            for (int i:manages[curr]){
                printf("Man : %d ; Node: %d\n",curr,i);
                q.push(i);
                time[i] += time[curr]+informTime[i];
                if (time[i]>maxTime)
                    maxTime = time[i];
                i++;
            }

        }
        return maxTime;

    }
};

int main(){
    Solution sol;
}
