#include <iostream>


using namespace std;

int main(){

  float n(0),k(0);

  cin >> n >> k;
  double checker = (n/k);
  if ( checker%2.0 != 0 ){
    cout << "YES" <<endl;
  }
  else {
    cout << "NO"<<endl;
  }
  
}
