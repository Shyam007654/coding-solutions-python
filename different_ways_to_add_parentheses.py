# Problem: 241. Different Ways to Add Parentheses
# Approach: Divide and conquer by splitting at each operator (+, -, *),
# recursively evaluating left and right sub-expressions with memoization.


class Solution:
    def diffWaysToCompute(self, expression):
        memo = {}

        def compute(expr):
            if expr in memo:
                return memo[expr]

            results = []
            for i, ch in enumerate(expr):
                if ch in "+-*":
                    left_vals = compute(expr[:i])
                    right_vals = compute(expr[i + 1 :])

                    for a in left_vals:
                        for b in right_vals:
                            if ch == "+":
                                results.append(a + b)
                            elif ch == "-":
                                results.append(a - b)
                            else:
                                results.append(a * b)

            if not results:
                results.append(int(expr))

            memo[expr] = results
            return results

        return compute(expression)
        
