#include <iostream>
#include <vector>

using namespace std;





bool in_used(vector<int>S,int a, int b , int c)
{
  int count = 0;

  for (vector<int>::size_type i =0 ; i!=S.size();i++){
    if (S[i] == a || S[i] == b || S[i]==c){
      count ++;
    } 
    if (count == 3){
      return true;
    }
  }
  if (count==3){
    return true;
  }
  return false;
}
int main(){

  int count(0);
  int n(0);
  cin >> n;
  vector<int> used;
  for (int a = 1; a < n; a++) {
    for (int b = 1; b < n; b++) {
      int c = a ^ b;
      if (c < n ) {
        cout << a <<" "<<b <<" "<<c<<"\n";
        used.push_back(a);
        used.push_back(b);
        used.push_back(c);
        count ++;
      }
    }
  }

  cout << count << endl;

}









