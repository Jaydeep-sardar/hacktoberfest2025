from collections import Counter

def minWindow(s: str, t: str) -> str:
    if not t or not s:
        return ""

    # Count frequency of characters in t
    t_count = Counter(t)
    required = len(t_count)  # unique characters in t that must be present

    # Sliding window pointers
    left = 0
    formed = 0  # number of unique characters in the current window that match t's requirement
    window_count = {}

    # Result variables -> (window length, left, right)
    ans = float("inf"), None, None

    for right, char in enumerate(s):
        # Add one character from the right to the window
        window_count[char] = window_count.get(char, 0) + 1

        # Check if current char satisfies requirement
        if char in t_count and window_count[char] == t_count[char]:
            formed += 1

        # Try to contract the window till it ceases to be 'desirable'
        while left <= right and formed == required:
            char = s[left]

            # Save the smallest window so far
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)

            # The character at the position pointed by the `left` pointer
            window_count[char] -= 1
            if char in t_count and window_count[char] < t_count[char]:
                formed -= 1

            left += 1

    return "" if ans[0] == float("inf") else s[ans[1] : ans[2] + 1]


# Example Usage
if __name__ == "__main__":
    s = "ADOBECODEBANC"
    t = "ABC"
    print(minWindow(s, t))  # Output: "BANC"
