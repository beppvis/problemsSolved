#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    void nums(int N) {
        // Use 1 << N instead of pow(2, N) for integer arithmetic
        int limit = 1 << N; 
        
        for (int n = 0; n < limit; n++) {
            // The formula for Gray Code: n XOR (n shifted right by 1)
            int gray = n ^ (n >> 1);
            
            cout << "Binary: " << n << " -> Gray Code: " << gray << endl;
        }
    }
};

int main() {
    Solution sol;
    sol.nums(2); // Output should be 0, 1, 3, 2
    return 0;
}
