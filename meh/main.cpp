#include <unordered_map>
#include <vector>
using namespace std;

class TreeNode{
	public:
		TreeNode* left;
		TreeNode* right;
		int val;
		
		TreeNode(int val){
			this->val = val;
			this->left = nullptr;
			this->right = nullptr;
		}
};


class Solution {
public:
  TreeNode *buildTree(vector<int> &preorder, vector<int> &inorder){ 
	int i = 0 ;
	for(int x : inorder){
		map[x] = i;
		i++;
	}
	int prePoint = 0;
   return builder(inorder, preorder,prePoint,0,inorder.size()-1);
  }

private:
	unordered_map<int, int> map;
  TreeNode* builder(vector<int>& inorder,vector<int>&preorder,int& prePoint,int left, int right){
		if (left > right)
			return nullptr;

		TreeNode* root = new TreeNode(preorder[prePoint++]);
			
		root->left = builder(inorder, preorder, prePoint, left, map[root->val]-1);
		root->right = builder(inorder, preorder, prePoint, map[root->val]+1,right);
		return root;
	}
  


};
