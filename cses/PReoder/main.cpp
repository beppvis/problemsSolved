#include <algorithm>
#include <bits/stdc++.h>
#include <iostream>
#include <string>
#include <unordered_map>
using namespace std;

class Solution{
    public:
    string getPalindrome(string& s){
        unordered_map<char, int> freq_map;
        const string no = "NO SOLUTION";
        int types = 0;
        for (char c : s){
            freq_map[c] += 1;
            types++;
        }
        if (types == 1)
            return s;
        int noOdds(0);
        string front;
        string mid;
        string back;
        for (auto const &[key,val]:freq_map){
            if (val %2 != 0){
                noOdds ++;
                 if (noOdds>1)
                    return no;
                for (int i = 0 ; i < val ; i++){
                    mid=mid+key;
                }
                continue;
            }
            for (int i = 0 ; i < val/2 ; i++){
                front = front + key;
            }
            int next = val - (val/2);
            for (int i = 0 ; i < next; i++){
                back=  key + back;
            }
                   }
        string out = front+mid+back;
        return out;
    }
};


int main(){
    Solution sol;
    string in;
    cin >> in;
    cout << sol.getPalindrome(in) << endl;
}
