#include <iostream>
#include <vector>
#include <cstdio>
using namespace std;




int main(){

    int n ,A,B;
    cin >> n >> A >> B;
    string s;
    cin >> s;
    vector<vector<pair<int,int>>> Aarr(n);

 for (int i = 0 ; i < n ; i++){
        for (int j = 0 ; j < n ; j++){
            Aarr[i].push_back({0,0});
        }
    }

    int anum(0);
    int bnum(0);
    for (int i = 0;i <n;i++){
       if (s[i]=='a') anum=1;
        if (s[i]=='b') bnum=1;
        Aarr[i][i] = {anum,bnum};
        anum = 0;
        bnum = 0;
    }

       for (int i = 0 ; i < n ; i++){
        for (int j = i+1 ; j < n ; j++){
            Aarr[i][j].first += Aarr[i][j-1].first + Aarr[j][j].first;
            Aarr[i][j].second += Aarr[i][j-1].second + Aarr[j][j].second;
        }
    }



    int count = 0;
    for (int i = 0 ; i < n ; i++){
       for (int j = 0 ; j < n ; j++){
            if (Aarr[i][j].first>= A && Aarr[i][j].second < B) count ++;
        }
    }
    cout << count << endl;




}
