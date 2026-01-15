#include <bits/stdc++.h>
#include <vector>
using namespace std;


typedef long long ll ;
typedef vector<int> vi;
typedef pair<int,int> pi;

#define GRID_SIZE 8
int reserved[GRID_SIZE][GRID_SIZE]; // for default ing to 0

int i = 0;

void solve(int y, vi diag1 ,vi diag2,vi columns){
	// two queens
    if (y == 8){
        // end  of the
		i++;
        return ;
    }
	for (int x = 0 ; x< GRID_SIZE ; x++){
		if (diag1[x+y]||diag2[x-y+GRID_SIZE+1]||columns[x]||reserved[x][y]) continue;
		columns[x] = diag2[x-y+GRID_SIZE+1] = diag1[x+y] = 1;
		solve(y+1,diag1,diag2,columns);
		columns[x] = diag2[x-y+GRID_SIZE+1] = diag1[x+y] = 0;
	}
}

int main(){
	vi diag1(GRID_SIZE+GRID_SIZE+1,0);
	vi diag2(GRID_SIZE+GRID_SIZE+1,0);
	vi columns(GRID_SIZE,0);

	char c;
	for (int j = 0 ; j < 8 ; j++){
		for (int k = 0 ; k < 8 ; k++){
			cin >> c;
			if (c == '*') reserved[k][j] =1;
		}
	}

	solve(0,diag1,diag2,columns);

	cout << i << endl;



}
