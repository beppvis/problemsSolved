
#include <iostream>


using namespace std;

int main(){

  string s_in;
  cin >> s_in;


  int pointer_pos = 0;
  int moved = 0;
  for (char c:s_in){

    int to_pos = c - 'a';
    int distance = 0;

    int d_moved = 0;

    if (pointer_pos < to_pos){
      distance = to_pos - pointer_pos;
      if (distance > 13){
        d_moved += (26- to_pos)+pointer_pos;
      }
      else {
        d_moved += to_pos - pointer_pos;
      }
    }
    if (pointer_pos > to_pos){
      distance = pointer_pos-to_pos;
      if (distance > 13){
        d_moved += (26+to_pos)- pointer_pos;
      }
      else {
        d_moved += pointer_pos-to_pos;
      }

    }

    pointer_pos = to_pos;
    moved += d_moved;
  }

  cout << moved << endl;

  return 0;
}
