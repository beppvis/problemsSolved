#include <algorithm>
#include <queue>
#include <set>
#include <tuple>
#include <utility>
#include <vector>
#include <cstdio>
using namespace std;

class Solution{
    public:


    vector<pair<int,int>> skyLineLeetcodeStyle(vector<vector<int>> cords){
        vector<pair<int, int>> points;
        vector<pair<int, int>> ans;

        for (auto cord : cords){
            points.push_back({cord[0],-cord[2]});
            points.push_back({cord[1],cord[2]});
        }

        sort(points.begin(),points.end());

        // hmm very sus about this
        multiset<int> pq;

        int onGoingHeight = 0 ;

        for (int i = 0 ; i < points.size(); i++){
            int currentPoint = points[i].first;
            int currentHeight = points[i].second;

            // start of a heiight, ie the left point of the given height
            if (currentHeight < 0){
                pq.insert(-currentHeight);
            }
            // end of the height, ie the right point of the given height
            else{
                pq.erase(pq.find(currentHeight));
            }
            int pq_top = *pq.rbegin();

            if (onGoingHeight != pq_top){
                onGoingHeight = pq_top;
                ans.push_back({currentPoint,onGoingHeight});
            }

        }


    }


    vector<vector<int>> skyLine(vector<vector<int>> input){
        priority_queue<vector<int>> maxHeap;
        int height(0);
        int right(0);
        int left(0);
        for (vector<int> in : input) {
            height = in[1];
            left= in[0];
            right = in[2];
            maxHeap.push({height,left,right});
        }

        vector<vector<int>> chosen;
        while (! maxHeap.empty()){
            vector<int> top = maxHeap.top();
            bool skip = false;
            left = top[1];
            right = top[2];
            maxHeap.pop();
            for (auto &c : chosen){
                if (right > c[0])
                    right = c[0];
                if (left < c[1])
                    left = c[1];
                if (left > c[0]&& right < c[1])
                    skip = true;
            }
            if (!skip){
                chosen.push_back({left,right});
            }

        }
        sort(chosen.begin(),chosen.end());
       return chosen;
    }
};


int main(){
    Solution sol;
    vector<vector<int>> input = {{1,2,3},{5,6,7},{2,3,4}};
    for (auto out : sol.skyLine(input)){
       printf("%d",out[0]);
       printf("%d",out[1]);
    }
}
