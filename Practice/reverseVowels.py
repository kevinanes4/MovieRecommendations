# Define a class called Solution that will contain our algorithm
class Solution:
    # Define a method called reverseVowels that takes a string parameter 's'
    # and returns a string. The '->' indicates the return type is a string.
    def reverseVowels(self, s: str) -> str:
        # Create a set data structure containing all vowels (both lowercase and uppercase)
        # A set is used for fast lookup to check if a character is a vowel
        vowels = set("aeiouAEIOU")
        # Convert the input string into a list of individual characters
        # This allows us to modify individual characters, since strings are immutable in Python
        chars = list(s)

        # Initialize two pointers: 'left' starts at index 0 (beginning of the list)
        # 'right' starts at the last index (len(chars) - 1) at the end of the list
        # We'll use these pointers to find and swap vowels from both ends
        left, right = 0, len(chars) - 1

        # Continue the loop as long as the left pointer hasn't passed the right pointer
        # This ensures we only process each character pair once
        while left < right:
            # Inner loop: move the left pointer to the right until we find a vowel
            # This skips over all consonants (non-vowels) from the left side
            while left < right and chars[left] not in vowels:
                left += 1
            # Inner loop: move the right pointer to the left until we find a vowel
            # This skips over all consonants (non-vowels) from the right side
            while left < right and chars[right] not in vowels:
                right -= 1

            # Swap the two vowels found at the left and right positions
            # The left side of the equation gets the value from the right, and vice versa
            # This is called simultaneous assignment in Python
            chars[left], chars[right] = chars[right], chars[left]

            # Move the left pointer one position to the right for the next iteration
            left += 1
            # Move the right pointer one position to the left for the next iteration
            right -= 1


        # Convert the list of characters back into a single string and return it
        # The join() method takes each character from the list and concatenates them together
        return "".join(chars)

        
# Prompt the user to enter a word and store it in the 'word' variable
# The input() function displays a message and waits for the user to type something
word = input("Enter a word: ")

# Create an instance (object) of the Solution class called 'solution'
# This allows us to use the reverseVowels method from the class
solution = Solution()
# Call the reverseVowels method with the user's word as input
# The result (reversed vowels) is stored in the 'result' variable
result = solution.reverseVowels(word)

# Display the original word that the user entered
print("Original: ", word)
# Display the word with reversed vowels
print("Result: ", result)