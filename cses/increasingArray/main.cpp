/*

5
3 2 5 1 7

3 2 -> 1
5 1 -> 4

===
5

*/



#include <vector>
#include <cstdio>
#include <iostream>
using namespace std;
using ll = long long;

class Solution{
public:
	ll incArray(vector<ll>& arr) {
		ll cost = 0;
		for (int i = 1 ; i < arr.size(); i++){
			if (arr[i]< arr[i-1]){
				cost +=  arr[i-1]-arr[i];
				arr[i] = arr[i-1];
			}
		}
		return cost;

	}
};


int main(){
    Solution sol;
	vector<ll> arr;
	int N;
	cin >> N;
	while (N--){
ll n;
cin >> n;
arr.push_back(n);
}
cout << sol.incArray(arr) << endl;
}
