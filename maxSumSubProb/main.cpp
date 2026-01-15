#include <iostream>
#include <ostream>
#include <vector>
#include <algorithm>
using namespace std;

int maxSubarraySum(vector<int> &arr) {
    // Stores the result (maximum sum found so far)
    int res = arr[0];           
    // Maximum sum of subarray ending at current position
    int maxEnding = arr[0];     
    int n = 0 ;

    for (int i = 1; i < arr.size(); i++) {
        // Either extend the previous subarray or start 
        // new from current element
        maxEnding = max(arr[i], maxEnding + arr[i]);
        if (maxEnding != arr[i])
            n++;

        // Update result if the new subarray sum is larger
        res = max(res, maxEnding);
    }

    cout << "N is : " << n << endl;
    return res;
}

int main() {
    vector<int> arr = {3,-5,7,-4,1,-8,3,-7,5,-9,5,-2,4};
    cout << maxSubarraySum(arr); 
    return 0;
}
