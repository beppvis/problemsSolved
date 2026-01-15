// Coin Piles CSES
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

class Solution{
    public:
    string yes = "YES";
    string no = "NO";
    bool canBeSolved(ll& x , ll& y) {
        if (x == 0 && y == 0)
            return true;
        ll z = x/2;
        if (z==0) return false;
        x = x-(2*z);
        y = y-(1*z);
        return canBeSolved(x, y) || canBeSolved(y, x);
    }
};


int main(){
    Solution sol;
    int tCase;
    cin >> tCase;
    while (tCase--) {
        ll x,y;
        cin >> x >> y;
        if (sol.canBeSolved(x, y) || sol.canBeSolved(y, x))
            cout << sol.yes << endl;
        else
            cout << sol.no<< endl;
    }
}
