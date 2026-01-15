#include <algorithm>
#include <iostream>
#include <vector>
#include <cstdio>
#include <string>
using namespace std;

class Solution{
public:
    int maxReps(string& s){
        char prev = s[0];
        int count = 0;
        int max_ = 0;

        for (char c : s){
            if (c == prev){
                count ++;
            }
            else{
                count=1;
            }
            max_ = max(count,max_);
            prev = c;
        }
        return max_;
    }
};


int main(){
    Solution sol;
    string s;
    cin >> s;
    cout << sol.maxReps(s) << endl;
}
