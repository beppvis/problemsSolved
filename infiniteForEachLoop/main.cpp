#include <iostream>
#include <vector>
#include <cstdio>
using namespace std;

int main(){

    vector<int> s;
    s.push_back(2);

    for (auto it = s.cbegin(); it != s.cend();it++ ){
        s.push_back(10);
        cout << 1;
    }

}
