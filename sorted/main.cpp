#include <ostream>
#include <vector>
#include <cstdio>
#include <iostream>
using namespace std;


typedef long long ll ;

int main(){
   cin.tie(0)->sync_with_stdio(0);
   cin.exceptions(cin.failbit);
   int n = 0;
   cin >> n;
   vector<ll> arr(n);
   bool flag = true;
   for (int i = 0 ; i < n; i++){
        ll d;
        cin >> d;
        arr[i] = d;
    }
    vector<ll> out;
    for (int k = 1 ; k <= n ;k++){
        ll prevSum = 0;
        flag = true;
        for (int i = 0; i < n-k+1; i ++){
        }
        if(flag)
            out.push_back(k);
    }
    for (int i = 0 ; i < out.size(); i++){
        cout << out[i] <<" ";
    }
    cout << endl;
}
