#include <bits/stdc++.h>
#include <cstdlib>
#include <vector>
using namespace std;
using ll = long long;

class Solution{
public:
       ll getDiff(vector<ll> &arr,int n,ll s){
        int total = 1 << n ;
        ll minDiff = s;
        for (int i = 0 ; i <= total ; i++ ){
            ll sA = 0;
            ll sB = 0;
            for (int j = 0 ; j < n ; j++){
                if (i&(1<<j)){
                    sA += arr[j];
                }
                else{
                    sB += arr[j];
                }
            }
            ll diff = abs(sA-sB);
            if (diff < minDiff) minDiff = diff;
        }
        return minDiff;
    }
};


int main(){
    Solution sol;
    int N;
    cin >> N;
    vector<ll> arr;
    ll s;
    for (int i = 0 ; i < N ; i++){
        ll num;
        cin >> num;
        arr.push_back(num);
        s += num;
    }
    cout << sol.getDiff(arr, N,s)<<endl; 

}

