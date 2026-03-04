import numpy as np

class DataAnalytics:
    
    def __init__(self):
        self.array = None   # Encapsulation
    
    # -----------------------------
    # ARRAY CREATION
    # -----------------------------
    def create_array(self):
        dim = int(input("Enter dimension (1/2): "))
        
        if dim == 1:
            elements = list(map(int, input("Enter elements separated by space: ").split()))
            self.array = np.array(elements)
        
        elif dim == 2:
            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))
            print("Enter elements row-wise:")
            elements = []
            for i in range(rows):
                row = list(map(int, input().split()))
                elements.append(row)
            self.array = np.array(elements)
        
        print("Array Created:\n", self.array)
    
    # -----------------------------
    # MATHEMATICAL OPERATIONS
    # -----------------------------
    def math_operations(self):
        if self.array is None:
            print("Create array first!")
            return
        
        print("1. Add  2. Subtract  3. Multiply  4. Divide")
        choice = int(input("Choose operation: "))
        
        value = int(input("Enter number: "))
        
        if choice == 1:
            print(self.array + value)
        elif choice == 2:
            print(self.array - value)
        elif choice == 3:
            print(self.array * value)
        elif choice == 4:
            print(self.array / value)
    
    # -----------------------------
    # STATISTICAL FUNCTIONS
    # -----------------------------
    def statistics(self):
        if self.array is None:
            print("Create array first!")
            return
        
        print("Sum:", np.sum(self.array))
        print("Mean:", np.mean(self.array))
        print("Median:", np.median(self.array))
        print("Standard Deviation:", np.std(self.array))
        print("Variance:", np.var(self.array))
        print("Min:", np.min(self.array))
        print("Max:", np.max(self.array))
    
    # -----------------------------
    # SEARCH
    # -----------------------------
    def search_value(self):
        value = int(input("Enter value to search: "))
        result = np.where(self.array == value)
        
        if len(result[0]) > 0:
            print("Value found at index:", result)
        else:
            print("Value not found")
    
    # -----------------------------
    # SORT
    # -----------------------------
    def sort_array(self):
        print("Ascending:", np.sort(self.array))
        print("Descending:", np.sort(self.array)[::-1])
    
    # -----------------------------
    # FILTER
    # -----------------------------
    def filter_array(self):
        value = int(input("Show elements greater than: "))
        print(self.array[self.array > value])
    
    # -----------------------------
    # MENU
    # -----------------------------
    def menu(self):
        while True:
            print("\n===== NumPy Analyzer =====")
            print("1. Create Array")
            print("2. Mathematical Operations")
            print("3. Statistical Analysis")
            print("4. Search")
            print("5. Sort")
            print("6. Filter")
            print("7. Exit")
            
            choice = int(input("Enter choice: "))
            
            if choice == 1:
                self.create_array()
            elif choice == 2:
                self.math_operations()
            elif choice == 3:
                self.statistics()
            elif choice == 4:
                self.search_value()
            elif choice == 5:
                self.sort_array()
            elif choice == 6:
                self.filter_array()
            elif choice == 7:
                print("Exiting Program...")
                break
            else:
                print("Invalid Choice")