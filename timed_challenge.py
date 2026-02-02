# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!
# TIMED CHALLENGE (Selected Question):
# 13. Balanced Symbols
# Check if the brackets in a string are balanced.
# Input: "{[()]}" -> True
# Input: "{[(])}" -> False

def is_balanced_symbols(text):
    if not isinstance(text, str):
        raise TypeError("is_balanced_symbols expects a string")

    pairs = {")": "(", "]": "[", "}": "{"}
    opens = set(pairs.values())
    stack = []

    for ch in text:
        if ch in opens:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False

    return len(stack) == 0


# Tests (multiple inputs + edge cases)
def _run_tests():
    # Given examples
    assert is_balanced_symbols("{[()]}") is True
    assert is_balanced_symbols("{[(])}") is False

    # Edge cases
    assert is_balanced_symbols("") is True                 # empty string
    assert is_balanced_symbols("no brackets here") is True # ignore other chars
    assert is_balanced_symbols("(((())))") is True
    assert is_balanced_symbols("(()") is False             # missing close
    assert is_balanced_symbols("())") is False             # extra close
    assert is_balanced_symbols("][") is False              # wrong order
    assert is_balanced_symbols("{[a+(b*c)] - 2}") is True  # mixed chars

    # Wrong data types
    try:
        is_balanced_symbols(None)
        assert False, "Expected TypeError for None"
    except TypeError:
        pass

    try:
        is_balanced_symbols(["{", "}"])
        assert False, "Expected TypeError for list"
    except TypeError:
        pass

    print("All tests passed!")


if __name__ == "__main__":
    _run_tests()
"""I chose a stack implemented with a Python list because balanced-symbol checking naturally follows last-in, first-out behavior.
Each time I see an opening bracket, I push it onto the stack, and each time I see a closing bracket, I pop and verify it matches.
This structure fits the task well because the most recent unmatched opening bracket must be matched first, and stack push/pop are O(1) operations.

The time limit pushed me toward a simple, reliable approach with minimal moving parts.
A dictionary for bracket pairs plus a stack is a common pattern, easy to code quickly, and easy to test.
I also decided to ignore non-bracket characters to make the function more practical and to reduce special-case handling.

Under time pressure, the biggest trade-off was choosing clarity and correctness over extra features.
For example, I did not attempt to return the index of the failure or a detailed error message, even though that could be helpful.
Instead, I returned a single True/False to match the prompt, and I added basic input validation (raising TypeError for non-strings) to prevent silent failures.
I also wrote a small test harness with typical cases and edge cases (empty string, wrong order, missing brackets, and wrong data types) to quickly confirm correctness without needing external tooling.
Overall, the solution is efficient (O(n) time, O(n) space worst case) and straightforward enough"""