# Given an integer x, return true if x is a palindrome, and false otherwise.

 

# Example 1:

# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.
# Example 2:

# Input: x = -121
# Output: false
# Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
# Example 3:

# Input: x = 10
# Output: false
# Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
 

# Constraints:

# -231 <= x <= 231 - 1
 

# Follow up: Could you solve it without converting the integer to a string?
class Solution:
    def isPalindrome(self, x: int):
        if x<0:
            return False
        if x==0:
            return True
        if x%10==0:
            return False
        elif x<10:
            return True
        divisor=0
        while x>9:
            x//=10
            divisor+=1
        temp=x
        reduced_num=34
        while reduced_num>10:
            l_digit=temp//(10**divisor)
            r_digit=temp%10
            if l_digit!=r_digit:
                return False
            reduced_num=(temp-(l_digit)*(10**divisor))//10
            divisor-=2
        if reduced_num<10:
            return True
                       