#include <cstdlib>
#include <fstream>
#include <string>
#include <vector>
#include <iostream>
#include <cstdio>
using namespace std;

class Solution{
public:
    int numOfZerosp1(){
        ifstream in("./in",ios_base::in);
        int point = 50;
        int passwd = 0;
        for (string line;getline(in,line);){
            string dir = line.substr(0,1);
            int mag = stoi(line.substr(1,line.size()));
            if (dir == "L"){
                point -= mag;
            }
            if (dir == "R"){
                point += mag;
            }
            if (point>99 || point < 0){
                point = point % 100;
            }
            if (point == 0)
                passwd ++;

        }
        return passwd;
    }
    int numOfZerosp2(){
        ifstream in("./in",ios_base::in);
        int point = 50;
        int passwd = 0;
        for (string line;getline(in,line);){
            string dir = line.substr(0,1);
            int mag = stoi(line.substr(1,line.size()));
            int prev;
            prev = point;
            if (dir == "L"){
                point -= mag;
            }
            if (dir == "R"){
                point += mag;
            }

            //passwd += (abs(point) / 100);
            //cout << "A : "<<abs(point-prev) / 100 << endl;
           if (point>99 || point < 0){
                point = point % 100;
                passwd+= (point/prev);
            }
           // cout << prev <<point << endl;
            
            if (point == 0)
                passwd ++;

        }
        return passwd;
    }

};


int main(){
    Solution sol;
    cout << sol.numOfZerosp2() << endl;
}
