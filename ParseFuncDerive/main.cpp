#include <cstdio>
#include <cstring>
#include <sstream>
#include <string>
using namespace std;

string tokenizer(string s){
    stringstream ss(s);
    string t;

    char del = ' ';

    while (getline(ss,t,del)) {
        printf("%s\n",t.c_str());
    }



    return "";
}




int main(){

    tokenizer("2 / 7 * w ^ 10");

}
