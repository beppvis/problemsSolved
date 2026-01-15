

#include <cstddef>
#include <cstdio>
struct Node{
   int data;
   Node* link;
   Node(int data){this->data = data;this->link = NULL;}
};


class LinkedList{
   public:
   Node* head;
   Node* NextJoinCurr(Node* T){
      if(T == NULL) return T;
      if (T->link == NULL) 
      {
         head = T ;
         return T;
      }
      Node* next = NextJoinCurr(T->link);
      next->link = T;
      T->link = NULL;
      return T;
   }
   void printIt(){
      Node* p = head;
      while (p!=NULL) {
         printf("%d\n",p->data);
         p = p->link; 
      }
   }

};


int main(){
   LinkedList list;
   Node T = Node(10);
   Node A = Node(11);
   Node B = Node(12);
   T.link = &A;
   A.link = &B;
   list.NextJoinCurr(&T);
   list.printIt();
}
