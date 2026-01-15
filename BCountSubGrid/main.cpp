#include <bits/stdc++.h>
#include <set>
#include <string>
#include <vector>
using namespace std;

int main(){

    set<vector<string>> uniqS; 


    int n,m;

    cin >> n >> m;
    vector<string> maze(n);

    for (int i = 0 ;  i < n ; i++)
        cin >> maze[i];



    int i = 0 ,j;

    for (int i = 0; i < n-m+1 ; i++){
        for (int j = 0; j < n-m+1 ; j++){
            vector<string> out;
            cout << "SUBSTR " <<endl;
            for (int x = i; x < i + m ;x++) {
                    out.push_back(maze[x].substr(i,i+m));
            }
            for (string c: out){
                cout << c << endl;
            }
            uniqS.insert(out);
        }
    }
    cout << uniqS.size() << endl;

}
