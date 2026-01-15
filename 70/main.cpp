#include <bits/stdc++.h>
#include <climits>
#include <vector>
using namespace std;

class Solution {
public:
    int climbStairs(int n) {
        vector<bool> solved(n+1,false); 
        vector<int> path(n,0);
        int out = climber(n,solved,path);
        return out;
    }
private:
    int climber(int n,vector<bool> &solved,vector<int>& path){
        if (n <= 3) return n;
        if (n == 0) return 1;
        if (n < 0) return 0;
        if (solved[n]) return path[n];

        path[n-1] = climber(n-1, solved, path);
        solved[n-1] = true;

        path[n-2] = climber(n-2, solved, path);
        solved[n-2] = true;
        path[n] = path[n-1] + path[n-2];

        return path[n];

    }
};
