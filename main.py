with open("file1.txt") as file1:
    with open("file2.txt") as file2:
        file1_data = file1.readlines()
        file1_num = []
        for val in file1_data:
            file1_num.append((val))
        print(f"File 1 numbers: {file1_num}")
        
        file2_data = file2.readlines()
        file2_num = []
        for val in file2_data:
            file2_num.append((val))
        print(f"File 2 numbers: {file2_num}")

        result = [int(num) for num in file1_num if num in file2_num]
        # for i in range(0, len(file1_num)):
        #     if file1_num[i] in file2_num:
        #         result.append(file1_num[i])
# Write your code above 👆

print(result)
 

