// /*
	5 
	// ====
	// 4 2 5 3 1
	// 4  5  1
	 2  3 

 */


#include <bits/stdc++.h>
using namespace std;

class Solution{
	public:
	void genPermSol(int n){
		if (n == 2|| n == 3 ) {
			cout << "NO SOLUTION" << endl;
			return;
		}
		for (int i = 2 ; i <= n;i+=2){
			cout << i << " ";
		}
		for (int i = 1 ; i <= n;i+=2){
			cout << i << " ";
		}
		cout << endl;
	}

};


int main(){
    	Solution sol;
	int N;
	cin >> N;
	sol.genPermSol(N);
}
