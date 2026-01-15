#include <climits>
#include <string>
#include <vector>
#include <cstdio>
#include <iostream>
using namespace std;


int main(){
    int T;
    scanf("%d",&T);
    while(T--){
        string s;
        cin >> s;
        bool cl = true;
        bool cr = true;
        // check left
        int len = s.length();
        int slen = len;
        if (s.at(0) == 62 && s.at(len-1) == 60){
            printf("-1\n");
            continue;
        }
        if (s.at(0) == 62)
            cl = false;
        if (s.at(len-1)==60)
            cr = false;

        int stars = 0 ;
        for (int i = 0 ; i < len;i++){
            if (s.at(i) == 42)
                stars++;
            if (cl && i != len-1 && s.at(i) == 60){
                len --;
            }
            if (cr && i != 0 && s.at(i) == 62){
                len --;
            }
        }
        if (stars == slen && slen > 1){
            printf("-1\n");
        }
        else if (stars == slen && slen == 1) {
            printf("%d\n",slen);
        }
        else{
            printf("%d\n",len);
        }
    }
}
