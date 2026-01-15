#include <iostream>
#include <vector>
#include <bits/stdc++.h>


using namespace std;

bool comp(int a, int b) { return a < b; }

int main(){
  int n(0);

  cin >> n;

  int taxi_count(0);
  vector<int> S;
  for (int i = 0 ; i < n;i ++){
    int x(0);
    cin >> x;
    if (x == 4){taxi_count ++;}
    else{
      S.push_back(x);
    }
  }

  sort(S.begin(),S.end(),comp);

  for (vector<int>::size_type ix = 0; ix != S.size(); ++ix){
    if (S[ix] < 4){

      if (ix == S.size()-1){
        taxi_count ++; 
        S.at(ix) = 0;
      }
      else{
        // add with next element
        S.at(ix+1) = S[ix+1] + S[ix];
        S.at(ix) = 0;
      
      }
    }
    else if (S[ix] > 4){
      if (ix == S.size() - 1){
        taxi_count ++;
        int extra = S[ix] - 4; 
        S.push_back(extra);
      }
      else{
        int extra = S[ix] - 4; 
        S.at(ix+1) = S.at(ix+1)+ extra;
        taxi_count ++;
        
      }
    }
    else if (S[ix] == 4){
      taxi_count ++;
      S.at(ix) = 0;
    }
    

  }



  cout << taxi_count << endl;
 
}



