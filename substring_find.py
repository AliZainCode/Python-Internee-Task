def longest_substring(s):
    max_len = 0 
    
    for start in range(len(s)):
        seen = []  
        for char in s[start:]:
            if char in seen:
                break  
            seen.append(char)

        max_len = max(max_len, len(seen))

    return max_len


while True:
    user_input = input("Enter a string : ")

    if len(user_input) == 0:
        print("Please enter a non-empty string!\n")
        continue

    length = longest_substring(user_input)
    print(f"Length of longest substring without repeating characters: {length}\n")
