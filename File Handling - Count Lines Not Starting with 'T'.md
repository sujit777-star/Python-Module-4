# File Handling in Python: Count Lines Not Starting with 'T'

## 🎯 Aim
To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 Algorithm
1. Open the file `story.txt` in **read mode**.
2. Initialize a counter `count` to zero.
3. Iterate through each line of the file:
   - Check if the first character of the line is **not** `'T'`.
   - If the line does not start with `'T'`, increment the `count` by 1.
4. After processing all lines, print the `count` value, which represents the number of lines that do not start with `'T'`.

## 🧾 Program

```python
import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "story.txt")
count = 0

with open(file_path, "r") as f:
    for line in f:
        if line and line[0] != 'T':
            count += 1

print("Number of lines not starting with 'T':", count)
```

## Output

![Output](screenshots/Question-5.png)

## Result

The program was executed successfully and counted the lines in `story.txt` not starting with `'T'`.
