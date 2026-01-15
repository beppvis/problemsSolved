#include <vector>
#include <iostream>
using namespace std;

class Solution{
    public:
    int missingNum(vector<int>& arr){
        int x1 = 0, x2 =0;
        for (int num : arr){
            x1 = x1 ^ num;
        }
        for (int i = 1  ; i <= arr.size()+1 ; i++){
            x2 = x2 ^i;
        }

        return x2^x1;
    }
};


int main(){
    Solution sol;
    vector<int> arr ;
    int N;
    cin >> N;
    for (int i = 0 ; i < N-1 ; i++){
        int n;
        cin >> n ;
        arr.push_back(n);
    }
    cout <<sol.missingNum(arr) << endl;
}
