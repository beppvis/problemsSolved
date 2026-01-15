#include <climits>
#include <vector>
#include <cstdio>
using namespace std;


int main(){
    int T;
    scanf("%d",&T);

    while(T--){
        int n,startPos=-1,endPos=n;
        scanf("%d",&n);
        int arr[1000000];
        int sn= 0;
        for (int i = 0 ; i < n ; i ++){
            int lrSum = (2*(i+1));
            int d;
            scanf("%d",&d);
            arr[i]=d;
            sn += arr[i];
            if (d < lrSum){
                if (startPos == -1){
                    startPos = i;
                    endPos = i;
                }
                else{
                    endPos = i;
                }
            }
        }
        if (startPos != -1){
            int lrSum = startPos+endPos+2;
            int sum  = 0;
            for (int i = 0 ; i < n ; i ++){
                if (i >= startPos && i <= endPos)
                    sum += lrSum; 
                else
                    sum += arr[i];
            }
            printf("%d\n",sum);
        }
        else{
            printf("%d\n",sn);
        }

    }
}
