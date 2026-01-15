#include <algorithm>
#include <bits/stdc++.h>
using namespace std;


typedef long long ll ;
typedef vector<int> vi;
typedef pair<int,int> pi;
typedef stack<int> si;


int satisfied(vi customers,vi apartments,int k){
	int start = 0;
	int startCust = 0;
	int out = 0 ;
	while (startCust < customers.size() && start < apartments.size()){
		int top = customers[startCust];
		for (int i = start ; i < apartments.size(); i++)
		{
			if (apartments[i] > top+k) break;
			if (apartments[i] < top-k) continue;
			start = i+1;
			out++;	
			break;
		}	
		startCust ++;
	}
	return out;
}

int main(){
	int n,m,k;	
	cin >> n >> m >> k;
    vi customers;
	for (int i = 0 ; i < n ; i++){
        int v;
        cin >> v;
        customers.push_back(v);
	}
	sort(customers.begin(),customers.end());
	vi apartments;
	for (int i = 0 ; i < m ; i++){
        int v;
        cin >> v;
        apartments.push_back(v);
	}
	sort(apartments.begin(),apartments.end());
	cout << satisfied(customers, apartments, k) << endl;


}
