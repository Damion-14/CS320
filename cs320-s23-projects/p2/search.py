class Node():
    def __init__(self, key):
        self.key = key
        self.values = []
        self.left = None
        self.right = None
    def __len__(self):
        size = len(self.values)
        if self.left != None:
            size += len(self.left.values)
        if self.right != None:
            size += len(self.right.values)  
        return size
    
    def lookup(self, key):
        if key == self.key:
            return self.values
        if key == self.left.key:
            return self.left.values
        if key == self.right.key:
            return self.right.values
        return []
    def count_leaves(self):
        if self.left == None and self.right == None:
            return 1
        elif self.left == None and self.right != None:
            return self.right.count_leaves()
        elif self.left != None and self.right == None:
            return self.left.count_leaves()
        return self.left.count_leaves() + self.right.count_leaves()
    
class BST():
    def __init__(self):
        self.root = None
        
    def add(self, key, val):
        if self.root == None:
            self.root = Node(key)

        curr = self.root
        while True:
            
            if key < curr.key:
                # go left
                if curr.left == None:
                    curr.left = Node(key)
                curr = curr.left
                
            elif key > curr.key:
                if curr.right == None:
                    curr.right = Node(key)
                curr = curr.right
                
            else:
                # found it!
                assert curr.key == key
                curr.values.append(val)
                break
    def __getitem__(self, key):
        return self.root.lookup(key)
    def __dump(self, node):
        if node == None:
            return
        self.__dump(node.right)            # 1
        print(node.key, ":", node.values)  # 2
        self.__dump(node.left)             # 3

    def dump(self):
        self.__dump(self.root)
    def lookup(self, key):
        if self.root == None:
            return None
        return self.root.lookup(key)
    def height(self, node):
        if node is None:
            return 0
        else:
            left_height = self.height(node.left)
            right_height = self.height(node.right)

            return 1 + max(left_height, right_height)

    def tree_height(self):
        return self.height(self.root)
    
    def count_leaves(self):
        return self.root.count_leaves()
    
     