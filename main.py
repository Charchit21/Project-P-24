def find_first_set_bit(n):
   
    if n == 0:
        return 0
    
    position = 1
    while (n > 0):
       
        if (n & 1):
            return position        
        n = n >> 1
        position += 1

try:
    num = int(input("Enter number: "))
    binary_repr = bin(num)[2:]
    
    result = find_first_set_bit(num)
    
    print(f"({binary_repr})")
    print(f"Position of the first set bit: {result}")
except ValueError:
    print("Please enter a valid integer.")