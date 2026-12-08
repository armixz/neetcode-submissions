class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_text = "".join(filter(str.isalnum, s)).lower()
        # print(cleaned_text)
        left = 0
        right = len(cleaned_text) - 1

        while left < right:
            if cleaned_text[left] == cleaned_text[right]:
                # print(cleaned_text[right])
                left += 1
                right -= 1
            else:
                return False
        return True