#include <iostream>

using namespace std;


int main(){
  int n(0),v(0);

  cin >> n >> v;

  int money_spent = 0;

  int pit_stops = n%v;

  // if (pit_stops == 0){
  //   money_spent += n;
  // }

  for (int i = 0 ; i<n; i+=v){
    money_spent += i;
  }


  cout << money_spent << endl;
  
}


