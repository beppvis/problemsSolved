#include <iostream>
#include <string>


using namespace std;

int main(){



  int N(0);
  string in("");
  cin >> N >>in;
  int out =0;
  for (int i = 0 ;i != in.size()-1; i ++ ){
    int c = in[i]-'0';
    int next_c = in[i+1]-'0';
    if ((i+1)%2 != 0 ){
      out = c & next_c;
    }
    else{
      out = c | next_c;
    }
    
    in.at(i+1) = (out==1)?'1':'0';
    cout<<c<<" "<<next_c<<" "<<out<<endl;
  }

  cout << in << endl;
  cout << out<<endl;
  
}
