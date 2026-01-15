#include <iostream>
#include <map>
#include <string>
using namespace std;

map<string,int> Cows;
int main() {
    Cows["Bessie"] = 7;
    Cows["Elsie"] = 7;
    Cows["Mildred"] = 7;
    int N = 0; 
    cin >> N;
    for (int i =0 ; i< N ; i++) {
        int day = 0 ,sum = 0;
        string cowname;
        cin >> day >> cowname >> sum;
        Cows[cowname] += sum;
    }

}
