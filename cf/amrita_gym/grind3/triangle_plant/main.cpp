#include <iostream>


using namespace std;


int main(){
  int n(0);


  cin >> n ;

  int nums=(3*n)+(n-1);

  // for (int i = 1 ; i<=n;i++){
  //   nums += nums; 
  //   nums += i*3;
  // }

  long long int ups = nums % 1000000007 ;

  cout << ups << endl;

  
}

