import re
import sys

with open('client/src/pages/DiseaseDetectionPage.tsx', 'r') as f:
    lines = f.readlines()

content = ''.join(lines)

# Simple brace matching
stack = []
brace_map = {'{': '}', '[': ']', '(': ')'}
close_map = {'}': '{', ']': '[', ')': '('}

for line_num, line in enumerate(lines, 1):
    # Remove comments and strings (simplified)
    stripped = line
    
    for i, char in enumerate(line):
        if char in '"\'' :
            continue
        if char in brace_map:
            stack.append((char, line_num, i))
        elif char in close_map:
            if stack and brace_map[stack[-1][0]] == char:
                stack.pop()
            elif not stack:
                print(f'Line {line_num}: Extra closing {char} found (stack empty)')
                break

if stack:
    print(f'Found {len(stack)} unclosed braces:')
    for char, line_num, col in stack[:10]:  # Show first 10
        print(f'  Line {line_num}, col {col}: Unclosed {char}')
else:
    print('No obvious brace mismatch found')
