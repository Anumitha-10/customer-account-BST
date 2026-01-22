class Node:
    def __init__(self, account_no, name):
        self.account_no = account_no
        self.name = name
        self.left = None
        self.right = None
class CustomerAccountBST:
    def __init__(self):
        self.root = None
    def insert(self, account_no, name):
        self.root = self._insert(self.root, account_no, name)
    def _insert(self, root, account_no, name):
        if root is None:
            return Node(account_no, name)
        if account_no < root.account_no:
            root.left = self._insert(root.left, account_no, name)
        elif account_no > root.account_no:
            root.right = self._insert(root.right, account_no, name)
        return root
    def search(self, account_no):
        return self._search(self.root, account_no)
    def _search(self, root, account_no):
        if root is None:
            return None
        if root.account_no == account_no:
            return root
        if account_no < root.account_no:
            return self._search(root.left, account_no)
        return self._search(root.right, account_no)
    def inorder(self):
        print("Customer Account Details (Sorted):")
        self._inorder(self.root)
    def _inorder(self, root):
        if root:
            self._inorder(root.left)
            print(f"Account No: {root.account_no}, Name: {root.name}")
            self._inorder(root.right)
    def find_min(self):
        current = self.root
        while current.left:
            current = current.left
        return current.account_no, current.name
    def find_max(self):
        current = self.root
        while current.right:
            current = current.right
        return current.account_no, current.name
bst = CustomerAccountBST()
bst.insert(1050, "Anu")
bst.insert(1020, "Ravi")
bst.insert(1100, "Priya")
bst.insert(1010, "Karthik")
bst.insert(1080, "Meena")
bst.insert(1150, "Arjun")
bst.inorder()
print()
search_acc = 1080
result = bst.search(search_acc)
if result:
    print(f"Account Found → Account No: {result.account_no}, Name: {result.name}")
else:
    print("Account not found")
min_acc = bst.find_min()
max_acc = bst.find_max()
print(f"Minimum Account → {min_acc[0]}, Name: {min_acc[1]}")
print(f"Maximum Account → {max_acc[0]}, Name: {max_acc[1]}")