#include <algorithm>
// AC
#include <cstdio>
#include <vector>
using namespace std;

class Solution {

public:
  int maxSubAvg(vector<int> &elems, int &n) {
    int maxAvg = 0;
    for(int i = 0 ; i < n ; i ++){
            if (elems[i]>maxAvg) maxAvg = elems[i];
    }
    for (int r = 0; r < n; r++) {
      for (int l = 0; l < r; l++) {
        int sum = 0;
        for (int i = l; i < r; i++)
          sum += elems[i];
        int g = 1/ (r - l);
        int avg = g * sum;
        maxAvg = max(maxAvg, avg);
      }
    }

    return maxAvg;
  }
};

int main() {
  Solution sol;
  int t(0);
  scanf("%d", &t);
  for (int tNo = 0; tNo < t; tNo++) {
    int n(0);
    scanf("%d", &n);
    vector<int> elems(n, 0);
    for (int i = 0; i < n; i++) {
      scanf("%d", &elems[i]);
    }
    int max = sol.maxSubAvg(elems, n);
    printf("%d\n", max);
  }
}
