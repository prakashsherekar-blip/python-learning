# Python Regular Expressions (`re`) — Beginner to Data Engineering

## 1. What is a Regular Expression?

A **regular expression (regex)** is a pattern used to search, extract, validate, split, or replace text.

Python provides the built-in `re` module.

```python
import re
```

Typical Data Engineering use cases:

- Extract transaction IDs from log files.
- Find numbers in API responses or text files.
- Clean unwanted characters from incoming data.
- Extract email addresses or dates from text.
- Split text using multiple delimiters.
- Standardize strings before loading data into Snowflake.

> Tip: Use raw strings (`r"..."`) for regex patterns. This avoids many backslash-escaping problems.

---

## 2. Important `re` Functions

### `re.search()`

Searches for the first match anywhere in the string.

```python
import re

text = "My order number is 12345"
result = re.search(r"\d+", text)

if result:
    print(result.group())
```

**Output:**

```text
12345
```

### `re.match()`

Checks for a match only at the beginning of the string.

```python
import re

text = "Python is easy"
result = re.match(r"Python", text)

print(result.group() if result else "No match")
```

**Output:**

```text
Python
```

If the pattern were `r"easy"`, it would not match because `easy` is not at the beginning.

### `re.findall()`

Returns all non-overlapping matches as a list.

```python
import re

text = "Order 101 has 5 products and costs 2500 rupees"

numbers = re.findall(r"\d+", text)

print(numbers)
```

**Output:**

```text
['101', '5', '2500']
```

### `re.finditer()`

Returns an iterator of match objects. Use it when you need match positions as well as matched text.

```python
import re

text = "TXN101 completed. TXN202 failed."

for match in re.finditer(r"TXN\d+", text):
    print(match.group(), match.start(), match.end())
```

**Output:**

```text
TXN101 0 6
TXN202 18 24
```

### `re.sub()`

Replaces matching text with another value.

```python
import re

text = "Data@Engineer#2026!"

cleaned = re.sub(r"[^A-Za-z0-9]", "", text)

print(cleaned)
```

**Output:**

```text
DataEngineer2026
```

### `re.split()`

Splits a string wherever the pattern matches.

```python
import re

text = "apple,banana;orange|grapes"

result = re.split(r"[,;|]", text)

print(result)
```

**Output:**

```text
['apple', 'banana', 'orange', 'grapes']
```

### `re.fullmatch()`

Checks whether the **entire string** matches the pattern.

```python
import re

code = "TXN12345"

if re.fullmatch(r"TXN\d{5}", code):
    print("Valid format")
else:
    print("Invalid format")
```

**Output:**

```text
Valid format
```

---

## 3. Common Regex Symbols

| Pattern | Meaning | Example |
|---|---|---|
| `\d` | Any digit (`0–9`) | `r"\d+"` |
| `\D` | Any non-digit | `r"\D+"` |
| `\w` | Word character: letters, digits, underscore | `r"\w+"` |
| `\W` | Non-word character | `r"\W+"` |
| `\s` | Whitespace (space, tab, newline) | `r"\s+"` |
| `\S` | Non-whitespace | `r"\S+"` |
| `.` | Any character except newline by default | `r"a.b"` |
| `^` | Start of string (or line in multiline mode) | `r"^Hello"` |
| `$` | End of string (or line in multiline mode) | `r"end$"` |
| `+` | One or more repetitions | `r"\d+"` |
| `*` | Zero or more repetitions | `r"\d*"` |
| `?` | Zero or one repetition | `r"colou?r"` |
| `{n}` | Exactly `n` repetitions | `r"\d{4}"` |
| `{n,m}` | Between `n` and `m` repetitions | `r"\d{2,4}"` |
| `[abc]` | One character from the set | `r"[aeiou]"` |
| `[A-Z]` | One uppercase English letter | `r"[A-Z]"` |
| `[^abc]` | One character not in the set | `r"[^0-9]"` |
| `(...)` | Capturing group | `r"(TXN)\d+"` |
| `\|` | Alternation (OR) | `r"cat\|dog"` |

### Examples of quantifiers

```python
import re

print(re.findall(r"\d+", "A12 B345 C6"))
# ['12', '345', '6']

print(re.findall(r"\d*", "A12 B3"))
# ['', '12', '', '', '3', '']

print(re.findall(r"\d{4}", "2024 2025 99"))
# ['2024', '2025']
```

**Important:** `*` can match an empty string. This is why `findall(r"\d*", ...)` may return empty matches. Use `+` when at least one digit is required.

### Character classes

```python
import re

text = "A1 B2 C3"

print(re.findall(r"[A-Z]", text))
# ['A', 'B', 'C']

print(re.findall(r"[0-9]", text))
# ['1', '2', '3']

print(re.findall(r"[^A-Z0-9 ]", "Data@2026!"))
# ['@', '!']
```

---

## 4. Useful Regex Flags

### Ignore case

`re.IGNORECASE` (also written `re.I`) makes matching case-insensitive.

```python
import re

text = "PYTHON python Python"

print(re.findall(r"python", text, re.IGNORECASE))
```

**Output:**

```text
['PYTHON', 'python', 'Python']
```

### Multiline mode

`re.MULTILINE` (or `re.M`) makes `^` and `$` match the start and end of each line.

```python
import re

text = "first line\nsecond line"

print(re.findall(r"^.*$", text, re.MULTILINE))
```

**Output:**

```text
['first line', 'second line']
```

---

## 5. Practical Data Engineering Examples

### Example 1: Extract numbers from text

```python
import re

text = "Order 101 has 5 products and costs 2500 rupees"

numbers = re.findall(r"\d+", text)

print(numbers)
```

**Output:**

```text
['101', '5', '2500']
```

### Example 2: Remove special characters

```python
import re

text = "Data@Engineer#2026!"

cleaned = re.sub(r"[^A-Za-z0-9]", "", text)

print(cleaned)
```

**Output:**

```text
DataEngineer2026
```

This pattern keeps English letters and digits and removes everything else.

### Example 3: Extract email-like strings

```python
import re

text = "Contact abc@gmail.com or xyz@yahoo.com for details"

emails = re.findall(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)

print(emails)
```

**Output:**

```text
['abc@gmail.com', 'xyz@yahoo.com']
```

This is a useful extraction pattern, but it is **not a complete email-address validator**. Real-world email validation has additional rules.

### Example 4: Extract transaction IDs

Assume transaction IDs follow the format `TXN` followed by digits.

```python
import re

text = "TXN101 completed. TXN202 failed. ABC303 ignored."

transaction_ids = re.findall(r"TXN\d+", text)

print(transaction_ids)
```

**Output:**

```text
['TXN101', 'TXN202']
```

### Example 5: Replace spaces with underscores

```python
import re

text = "Snowflake Data Engineering Python"

result = re.sub(r"\s+", "_", text)

print(result)
```

**Output:**

```text
Snowflake_Data_Engineering_Python
```

### Example 6: Extract a date

Assume dates appear in `YYYY-MM-DD` format.

```python
import re

text = "Created on 2026-12-17 and updated on 2026-12-18"

dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)

print(dates)
```

**Output:**

```text
['2026-12-17', '2026-12-18']
```

This checks the text shape, not whether the date is a real calendar date. Use Python's `datetime` module for calendar validation.

### Example 7: Clean currency text

```python
import re

amount = "₹ 2,50,000.75"

cleaned = re.sub(r"[^\d.]", "", amount)

print(cleaned)
```

**Output:**

```text
250000.75
```

The result is a string. Convert it to `float` or, for accurate financial calculations, use `decimal.Decimal`.

```python
from decimal import Decimal

value = Decimal(cleaned)
print(value)
```

### Example 8: Get match positions with `finditer()`

```python
import re

text = "TXN101 completed. TXN202 failed."

for match in re.finditer(r"TXN\d+", text):
    print("ID:", match.group())
    print("Start:", match.start())
    print("End:", match.end())
```

**Output:**

```text
ID: TXN101
Start: 0
End: 6
ID: TXN202
Start: 18
End: 24
```

---

## 6. `group()`, `start()`, and `end()`

Regex match objects provide useful methods:

- `group()` returns the matched text.
- `start()` returns the starting index.
- `end()` returns the ending index.
- `span()` returns `(start, end)`.

```python
import re

text = "Order ID: 12345"

match = re.search(r"\d+", text)

if match:
    print(match.group())
    print(match.start())
    print(match.end())
    print(match.span())
```

**Output:**

```text
12345
10
15
(10, 15)
```

---

## 7. `search()` vs `match()` vs `fullmatch()`

| Function | Where does it look? | Typical use |
|---|---|---|
| `re.search()` | Anywhere in the string | Find a pattern in text |
| `re.match()` | Only at the beginning | Check a prefix |
| `re.fullmatch()` | Entire string must match | Validate a complete format |

Example:

```python
import re

text = "Hello Python"

print(bool(re.search(r"Python", text)))     # True
print(bool(re.match(r"Python", text)))      # False
print(bool(re.fullmatch(r"Hello Python", text)))  # True
```

---

## 8. Common Beginner Mistakes

1. **Forgetting to import `re`:**
   ```python
   import re
   ```

2. **Using `match()` when the pattern can occur anywhere:** use `search()` or `findall()` instead.

3. **Forgetting that `findall()` returns a list:** even when it finds only one match.

4. **Using `*` when at least one character is required:** `\d*` can match an empty string; `\d+` requires one or more digits.

5. **Not using raw strings:** prefer `r"\d+"` to `"\d+"`.

6. **Assuming a regex pattern fully validates complex data:** a pattern that extracts an email or date-like string does not necessarily prove it is valid.

---

## 9. Interview-Ready Explanation

**Question: What is Regular Expression in Python?**

A regular expression is a sequence of characters that defines a search pattern. In Python, we use the built-in `re` module to search, extract, validate, split, and replace text.

For example, `re.findall(r"\d+", text)` extracts all groups of digits from a string. In Data Engineering, regex is useful for parsing log files, extracting transaction IDs, cleaning incoming text data, and standardizing data before loading it into a data warehouse.

**Question: Difference between `search()`, `match()`, and `findall()`?**

- `search()` returns the first match anywhere in the string.
- `match()` checks only from the beginning of the string.
- `findall()` returns all non-overlapping matches as a list.

**Question: How do you remove special characters from a string?**

```python
cleaned = re.sub(r"[^A-Za-z0-9]", "", text)
```

This replaces characters other than English letters and digits with an empty string.

---

## 10. Practice Exercises

Try solving these yourself before checking the answers.

### Exercise 1 — Extract numbers

Input:

```python
text = "Order 101 has 5 products and costs 2500 rupees"
```

Task: Extract all numbers.

<details>
<summary>Show answer</summary>

```python
import re

numbers = re.findall(r"\d+", text)
print(numbers)
```

Output:

```text
['101', '5', '2500']
```

</details>

### Exercise 2 — Remove special characters

Input:

```python
text = "Data@Engineer#2026!"
```

Task: Keep only English letters and digits.

<details>
<summary>Show answer</summary>

```python
import re

cleaned = re.sub(r"[^A-Za-z0-9]", "", text)
print(cleaned)
```

Output:

```text
DataEngineer2026
```

</details>

### Exercise 3 — Extract email-like strings

Input:

```python
text = "Contact abc@gmail.com and xyz@yahoo.com"
```

Task: Extract the email-like strings.

<details>
<summary>Show answer</summary>

```python
import re

emails = re.findall(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)
print(emails)
```

Output:

```text
['abc@gmail.com', 'xyz@yahoo.com']
```

</details>

### Exercise 4 — Extract transaction IDs

Input:

```python
text = "TXN101 completed. TXN202 failed."
```

Task: Extract IDs that start with `TXN` and end with digits.

<details>
<summary>Show answer</summary>

```python
import re

ids = re.findall(r"TXN\d+", text)
print(ids)
```

Output:

```text
['TXN101', 'TXN202']
```

</details>

### Exercise 5 — Replace spaces with underscores

Input:

```python
text = "Snowflake Data Engineering Python"
```

Task: Replace one or more whitespace characters with `_`.

<details>
<summary>Show answer</summary>

```python
import re

result = re.sub(r"\s+", "_", text)
print(result)
```

Output:

```text
Snowflake_Data_Engineering_Python
```

</details>

---

## 11. Quick Revision Cheat Sheet

| Requirement | Regex / Function |
|---|---|
| Find digits | `r"\d+"` |
| Find letters | `r"[A-Za-z]+"` |
| Find whitespace | `r"\s+"` |
| Find word characters | `r"\w+"` |
| Extract all matches | `re.findall()` |
| Find first match anywhere | `re.search()` |
| Check from string start | `re.match()` |
| Validate the whole string format | `re.fullmatch()` |
| Replace matching text | `re.sub()` |
| Split using a pattern | `re.split()` |
| Get match positions | `re.finditer()` |
| Ignore uppercase/lowercase | `re.IGNORECASE` |

## 12. What to Practise First

Focus on these patterns until you can write them without looking:

```python
r"\d+"                 # One or more digits
r"[A-Za-z]+"           # One or more English letters
r"\s+"                 # One or more whitespace characters
r"TXN\d+"              # TXN followed by one or more digits
r"\d{4}-\d{2}-\d{2}"   # Date-shaped text: YYYY-MM-DD
r"[^A-Za-z0-9]"        # A character other than an English letter or digit
```

**Data Engineering tip:** Regex is useful for text parsing and cleaning. For structured data, prefer Python's CSV/JSON/date libraries or database SQL functions when they provide a clearer and safer solution.
