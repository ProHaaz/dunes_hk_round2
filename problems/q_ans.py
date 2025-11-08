
q1 = '''
<h1 class="qstn">Q1. Find the Maximum Length of Ascending Subsequence</h1>
<h3>Given an integer array <code>nums</code>, return the length of the longest strictly increasing 
subsequence.</h3>

<h3>A subsequence is an array that can be derived from another array by deleting 
some or no elements without changing the order of the remaining elements.</h3>

    
<h3><b>Example 1:</b></h3>
<div class="example">
    <code class="code-block">
        <b>Input:</b> nums = [10,9,2,5,3,7,101,18] <br>
        <b>Output:</b> 4 <br>
        <b>Explanation:</b> The longest increasing subsequence is [2,3,7,101], therefore the 
        length is 4. <br><br>

    </code>
</div>

<h3><b>Example 2:</b></h3>
<div class="example">
    <code class="code-block">
        <b>Input:</b> nums = [0,1,0,3,2,3] <br>
        <b>Output:</b> 4 <br><br>

    </code>
</div>

<h3><b>Example 3:</b></h3>
<div class="example">
    <code class="code-block">
        <b>Input:</b> nums = [7,7,7,7,7,7,7] <br>
        <b>Output:</b> 1 <br><br>

    </code>
</div>

        '''
tc_1 = [[1, 2, 2, 3, 3, 4, 4, 5, 5],
        [1, 2, 3, 0, -1, 4, 5, 6, 7],
        [141,238,170,166,119,203,194,115,280,50,211,135,274,177,249,258,114,269,55,280,175,87,109,101,166,201,56,236,171,57,198,113,215,131,168,51,204,245,55,229,228,124,89,76,229,233,57,69,144,120,202,128,68,96,62,63,98,118,78,177,237,156,76,249,99,168,202,130,189,198,270,86,248,262,62,170,146,210,109,287,229,90,143,157,250,261,186,127,233,137,148,92,149,276,219,58,112,218,245,294,283,171,178,213,108,293,58,157,58,95,202,193,91,107,57,276,139,80,58,262,268,226,173,62,79,195,249,124,266,260,112,277,279,131,85,164,219,292,201,184,216,187,256,108,210,175,245,145,191,204,261,59,57,226,167,194,222,153,210,65,77,85,237,96,65,95,84,273,284,273,172,249,176,276,98,103,262,209,282,70,244,193,220,174,127,240,236,85,212,95,64,194,219,93,246,263,199,239,87,72,75,190,189,143,90,85,267,265,166,72,185,189,287,293,272,230,288,256,209,159,216,161,74,128,100,214,95,127,157,193,93,178,139,187,298,62,134,242,170,142,257,77,160,123,203,249,101,140,218,113,65,222,247,77,93,133,83,296,81,158,81,203,252,145,127,135,124,219,73,228,105,156,198,233,101,175,90,105,274,221,285,288,76,267,66,286,228,248,274,244,290,109,227,73,155,73,214,189,142,261],
        [],
        [9, 8, 7, 6, 5],
        [1, 3, 2, 4, 3, 5],
]
ans_1 = [5,
         7,
         31,
         0,
         1,
         4
]
ansof1 = '''
if not arr:
    print(0)

n = len(arr)
dp = [1] * n

for i in range(1, n):
    for j in range(i):
        if arr[j] < arr[i]:
            dp[i] = max(dp[i], dp[j] + 1)

print(max(dp)) 

'''

q2 = '''
<h1 class="qstn">Q2. Find Minimum Steps to Target in Circular Array</h1>


        <h3>You are given a 0-indexed circular string array <code>words</code< and a string <code>target</code>. 
        A circular array means that the array's end connects to the array's beginning.  </h3>

        <h3>Formally, the next element of <code>words[i]</code> is <code>words[(i + 1) % n]</code> 
        and the previous element of <code>words[i]</code> is <code>words[(i - 1 + n) % n]</code>, 
        where <code>n</code> is the length of <code>words</code>.</h3>
        
        <h3>Starting from <code>startIndex</code>, you can move to either the next word or the 
        previous word with <code>1</code> step at a time.</h3>
        
        <h3>Return the shortest distance needed to reach the string <code>target</code>. 
        If the string <code>target</code> does not exist in <code>words</code>, return <code>-1</code>.</h3>

        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> words = ["hello","i","am","dunes","hello"], target = "hello", startIndex = 1 <br>
                <b>Output:</b> 1 <br>
                <b>Explanation:</b> <pre>We start from index 1 and can reach "hello" by
- moving 3 units to the right to reach index 4.
- moving 2 units to the left to reach index 4.
- moving 4 units to the right to reach index 0.
- moving 1 unit to the left to reach index 0.
The shortest distance to reach "hello" is 1.</pre>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> words = ["a","b","hackathon"], target = "hackathon", startIndex = 0  <br>
                <b>Output:</b> 1 <br>
                <b>Explanation:</b> <pre>We start from index 0 and can reach "hackathon" by
- moving 2 units to the right to reach index 3.
- moving 1 unit to the left to reach index 3.
The shortest distance to reach "hackathon" is 1.</pre>
            </code>
        </div>
        
        <h3><b>Example 3:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> words = ["i","eat","apple"], target = "ate", startIndex = 0  <br>
                <b>Output:</b> -1 <br>
                <b>Explanation:</b> Since "ate" does not exist in words, we return -1. <br><br>
            </code>
        </div>
        '''
tc_2 = [[["apple", "banana", "cherry", "apple", "date", "apple"],3, "apple"],
        [["apple", "banana", "cherry"],1, "date"],
        [["apple", "banana", "cherry", "date"], 3, "banana"],
        [["apple"] * 100 + ["banana"], 50, "banana"],
        [["apple", "banana", "cherry", "date"], 2, "apple"]]
ans_2 = [0,
         -1,
         2,
         50,
         2
         ]
ansof2 = '''
if target not in words:
    print(-1)
else:
    ri,li = startIndex,startIndex
    rd = 0
    ld = 0
    n = len(words)
    while True:
        if words[ri] == target:
            print(rd)
            break
        elif words[li] == target:
            print(ld)
            break
        
        ri = (ri + 1) % n
        li = (li - 1 + n) % n
        rd +=1
        ld+= 1
'''



q3 = '''
<h1 class="qstn">Q3. Number to English Phrase Converter</h1>


        <h3>Convert a non-negative integer <code>num</code> to its English words representation.</h3>

        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> num = 123 <br>
                <b>Output:</b>"One Hundred Twenty Three"<br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> num = 1234567
                  <br>
                <b>Output:</b> "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven" <br><br>
            </code>
        </div>
        
        <h3><b>Example 3:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> num = 13  <br>
                <b>Output:</b> "Thirteen" <br><br>
            </code>
        </div>
        '''
tc_3 = [
    1002003,
    987654321,
    999999,
    0,
    11
]
ans_3 = [
    "One Million Two Thousand Three",
    "Nine Hundred Eighty Seven Million Six Hundred Fifty Four Thousand Three Hundred Twenty One",
    "Nine Hundred Ninety Nine Thousand Nine Hundred Ninety Nine",
    "Zero",
    "Eleven"
]

ansof3 = '''

if num == 0:
    print("Zero")

else:
    # Lists to map numbers to words
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    thousands = ["", "Thousand", "Million", "Billion"]

    # Helper function to convert a number less than 1000 to words
    def three_digits_to_words(n):
        if n == 0:
            return ""
        elif n < 10:
            return ones[n]
        elif n < 20:
            return teens[n - 10]
        elif n < 100:
            return tens[n // 10] + (" " + ones[n % 10] if n % 10 != 0 else "")
        else:
            return ones[n // 100] + " Hundred" + (" " + three_digits_to_words(n % 100) if n % 100 != 0 else "")

    result = ""
    thousand_index = 0

    # Process each group of three digits
    while num > 0:
        if num % 1000 != 0:
            result = three_digits_to_words(num % 1000) + " " + thousands[thousand_index] + (" " + result if result else "")
        num //= 1000
        thousand_index += 1

    print(result.strip())
'''



q4 = '''
<h1 class="qstn">Q4. Compress String</h1>


        <h3>You are given a string <code>s</code> containing english words. Compress <code>s</code> by 
        using the following algorithm.</h3>


        <h3>Replace each word, that is repeated more than once, with a number representing the word, 
        in its order of appearance.</h3>
        
        <h3>Print the compressed string</h3>


        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> s = "Ask not what your country can do for you -- ask what you can do for your country" <br>
                <b>Output:</b> "1 not 2 3 4 5 6 7 8 -- 1 2 8 5 6 7 3 4" <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> "How much wood could a woodchuck chuck if a woodchuck could chuck wood"  <br>
                <b>Output:</b> "How much 1 2 3 4 5 if 3 4 2 5 1"  <br><br>
            </code>
        </div>
        
        <h3><b>Example 3:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> "unique words in sequence"  <br>
                <b>Output:</b> "unique words in sequence" <br><br>
            </code>
        </div>
        '''
tc_4 = ["I love to write code Code is my life and love I couldn't think of anything that is better",
        "repeat repeat",
        "the quick brown fox jumps over the lazy dog tHe"]
ans_4 = ["1 2 to write 3 3 4 my life and 2 1 couldn't think of anything that 4 better",
         "1 1",
         "1 quick brown fox jumps over 1 lazy dog 1"]
ansof4 = '''

w = []
s = s.lower().split()
ind = 1

for i in s:
    if s.count(i) > 1:
        if i not in w:
            w.append(i)
            w.append(str(ind))
            while i in s:
                s[s.index(i)] = str(ind)
            ind += 1

print(" ".join(s))

'''


q5 = '''
<h1 class="qstn">Q5. Boolean Parenthesization</h1>


        <h3>Given a boolean expression <code>s</code> of length <code>n</code> with following symbols.</h3>
        
        <h3><pre>Symbols
    'T' ---> true
    'F' ---> false
and following operators filled between symbols
Operators
    &   ---> boolean AND
    |   ---> boolean OR
    ^   ---> boolean XOR</pre></h3>
    
    <h3>Count the number of ways we can parenthesize the expression so that the value of 
    expression evaluates to true.</h3>

    <h3>Note: The answer can be large, so return it with modulo 1003</h3>

        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> s = T|T&F^T <br>
                <b>Output:</b> 4 <br>
                <b>Explanation:</b> The expression evaluates to true in 4 ways ((T|T)&(F^T)), 
                (T|(T&(F^T))), (((T|T)&F)^T) and (T|((T&F)^T)). <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> s = T^F|F  <br>
                <b>Output:</b> 2 <br>
                <b>Explanation:</b> ((T^F)|F) and (T^(F|F)) are the only ways. <br><br>
            </code>
        </div>
        '''

tc_5 = [
    "T^F^T^F",
    "T|T&F^T",
    "T&T|T^T&F^T",
    "T^F^T^F",
    "F|F|F"
]
ans_5 = [
    2,
    4,
    2,
    1,
    0
]
ansof5 = '''
'''



q6 = '''
<h1 class="qstn">Q6. Minimum Swaps to Reach Target String</h1>


        <h3>Strings <code>s1</code> and <code>s2</code> are <code>k</code>-similar 
        (for some non-negative integer <code>k</code>) if we can swap the positions of two letters in 
        <code>s1</code> exactly <code>k</code> times so that the resulting string equals <code>s2</code>.</h3>

    <h3>Given two anagrams <code>s1</code> and <code>s2</code>, return the smallest <code>k</code> 
    for which <code>s1</code> and <code>s2</code> are <code>k</code>-similar.</h3>

        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> s1 = "ab", s2 = "ba" <br>
                <b>Output:</b> 1 <br>
                <b>Explanation:</b> The two string are 1-similar because we can use one swap to change 
                s1 to s2: "ab" --> "ba". <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> s1 = "abc", s2 = "bca"  <br>
                <b>Output:</b> 2 <br>
                <b>Explanation:</b> The two strings are 2-similar because we can use two swaps 
                to change s1 to s2: "abc" --> "bac" --> "bca". <br><br>
            </code>
        </div><br>
        
        <h3><b>Constraints</b></h3>
        <div class="example">
            <code class="code-block">
                <b>○</b> 1 <= s1.length <= 20  <br>
                <b>○</b> s2.length == s1.length  <br>
                <b>○</b> s1 and s2 contain only lowercase letters from the set {'a', 'b', 'c', 'd', 'e', 'f'}.  <br>
                <b>○</b> s2 is an anagram of s1.  <br>
                <br>
            </code>
        </div>
        '''

tc_6 = [
    ["abac", "baca"],
    ["ab","ba"],
    ["abcd", "abcd"],
    ["abab", "baba"],
    ["abcdefghijklmnopqrstuv", "abcfedghijklmnopqrstuv"]
]
ans_6 = [
    2,
    1,
    0,
    2,
    1
]
ansof6 = '''
from collections import deque


def get_neighbors(s, s2):
    i = 0
    while s[i] == s2[i]: i += 1 # find char that is different to swap
    for j in range(i+1, len(s)):
        if s[j] == s2[i] and s[j] != s2[j]: # only swap if getting closer to s2
            # swap s[i] with s[j]
            yield s[:i] + s[j] + s[i+1:j] + s[i] + s[j+1:]

if s1 == s2: 
    print(0)

else:

    queue = deque([(s1, 0)])
    visited = set()

    while queue:
        s, k = queue.popleft()
        if s == s2: 
            print(k)
            break
        for n in get_neighbors(s, s2):
            if n in visited: continue
            visited.add(n)
            queue.append((n, k+1))
    else:
        print(-1)'''




q7 = '''
<h1 class="qstn">Q7. Circular Array Transformation Based on Key</h1>


        <h3>You have a bomb to defuse, and your time is running out! Your informer will 
        provide you with a circular array <code>code</code> of length of <code>n</code> and a key <code>k</code>.</h3>
        
        <h3>To decrypt the code, you must replace every number. All the numbers are replaced 
        simultaneously.</h3>
        
        <h3><pre>→ If <code>k > 0</code>, replace the <code>i</code>th number with the sum of the next <code>k</code> 
  numbers.
→ If k < 0, replace the ith number with the sum of the previous k 
  numbers.
→ If k == 0, replace the ith number with 0.</pre></h3>

        <h3>As code is circular, the next element of <code>code[n-1]</code> is <code>code[0]</code>, and the previous 
        element of <code>code[0]</code> is <code>code[n-1]</code>.</h3>
        
        <h3>Given the circular array <code>code</code> and an integer key <code>k</code>, return the decrypted code to 
        defuse the bomb!</h3>


        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> code = [5,7,1,4], k = 3 <br>
                <b>Output:</b> [12,10,16,13] <br>
                <b>Explanation:</b> Each number is replaced by the sum of the next 3 numbers. The 
                decrypted code is [7+1+4, 1+4+5, 4+5+7, 5+7+1]. Notice that the numbers wrap around. <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> code = [1,2,3,4], k = 0  <br>
                <b>Output:</b> [0,0,0,0] <br>
                <b>Explanation:</b>  When k is zero, the numbers are replaced by 0. <br><br>
            </code>
        </div>
        
        <h3><b>Example 3:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> code = [2,4,9,3], k = -2  <br>
                <b>Output:</b> [12,5,6,13] <br>
                <b>Explanation:</b> The decrypted code is [3+9, 2+3, 4+2, 9+4]. Notice that the 
                numbers wrap around again. If k is negative, the sum is of the previous numbers. <br><br>
            </code>
        </div><br>

        <h3><b>Constraints</b></h3>
        <div class="example">
            <code class="code-block">
                <b>○</b> n == code.length  <br>
                <b>○</b> 1 <= n <= 100  <br>
                <b>○</b> 1 <= code[i] <= 100  <br>
                <b>○</b> -(n - 1) <= k <= n - 1  <br>
                <br>
            </code>
        </div>
        '''

tc_7 = [
    [[1, 2, 3, 4],0],
    [[2, 4, 9], 3],
    [[2,4,9,3], -2],
    [[5,7,1,4], 3]
]
ans_7 = [
    [0,0,0,0],
    [15,15,15],
    [12,5,6,13],
    [12,10,16,13]
]
ansof7 = '''

if k== 0:
    print([0 for i in range(len(code))])
elif k > 0:
    l = []
    nl = code*3
    for i in range(len(code)):
        s = 0
        for j in range(1,k+1):
            s += nl[i+j]
        l.append(s)
    print(l)


elif k<0:
    l = []
    k = abs(k)
    nl = code*3
    for i in range(len(code)):
        s = 0
        for j in range(1,k+1):
            s += nl[((2*len(code))+i)-j]
        l.append(s)
    print(l)

'''



q8 = '''
<h1 class="qstn">Q8. Detect Anagram Occurrences in String</h1>


        <h3>Given a string <code>s</code> and a non-empty string <code>p</code>, find all the start indices of 
        <code>p</code>'s anagrams in <code>s</code>.</h3>


        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> s = "abab", p = "ab" <br>
                <b>Output:</b> [0, 1, 2] <br>
                <b>Explanation:</b> All substrings of length 2 in s are "ab", "ba", "ab", which are 
                anagrams of "ab". <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> s = "cbaebabacd", p = "abc" <br>
                <b>Output:</b> [0, 6] <br>
                <b>Explanation:</b> The substrings "cba" and "bac" are anagrams of "abc", 
                starting at indices 0 and 6, respectively. <br><br>
            </code>
        </div>

        '''

tc_8 = [
    ["cbaebabacd", "abc"],
    ["abab", "ab"],
    ["abcdef", "gh"],
    ["a", "a"]
]
ans_8 = [
    [0, 6],
    [0, 1, 2],
    [],
    [0]
]
ansof8 = '''

if k== 0:
    print([0 for i in range(len(code))])
elif k > 0:
    l = []
    nl = code*3
    for i in range(len(code)):
        s = 0
        for j in range(1,k+1):
            s += nl[i+j]
        l.append(s)
    print(l)


elif k<0:
    l = []
    k = abs(k)
    nl = code*3
    for i in range(len(code)):
        s = 0
        for j in range(1,k+1):
            s += nl[((2*len(code))+i)-j]
        l.append(s)
    print(l)

'''



q9 = '''
<h1 class="qstn">Q9. Days Elapsed Between Two Given Dates</h1>


        <h3>Write a program to count the number of days between two dates.</h3>

        <h3>The two dates are given as strings, their format is <code>YYYY-MM-DD</code> as shown in the examples.</h3>


        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> date1 = "2019-06-29", date2 = "2019-06-30" <br>
                <b>Output:</b> 1 <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> date1 = "2020-01-15", date2 = "2019-12-31" <br>
                <b>Output:</b> 15 <br><br>
            </code>
        </div><br>
        
        <h3><b>Constraints:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>○</b> The given dates are valid dates between the years 1971 and 2100. <br>
            </code>
        </div>

        '''

tc_9 = [
    ["2020-01-15","2019-12-31"],
    ["2019-12-31", "2020-01-01"],
    ["2022-05-15", "2022-06-15"],
    ["2024-02-01","2024-03-01"],
    ["1971-01-01", "2100-12-31"],
    ["2024-02-28", "2024-03-01"],
    ["1920-01-01", "2020-01-01"]
]
ans_9 = [
    15,
    1,
    31,
    29,
    47481,
    2,
    36525
]
ansof9 = '''
from datetime import datetime as dt


date1 = date1.split('-')
date2 = date2.split('-')
date1 = [int(i) for i in date1]
date2 = [int(i) for i in date2]
m = dt(date1[0], date1[1], date1[2])
n = dt(date2[0], date2[1], date2[2])
print(abs((n-m).days))

'''



q10 = '''
<h1 class="qstn">Q10. Kth Missing Positive Number</h1>


        <h3>Given an array <code>arr</code> of positive integers sorted in a strictly increasing order, and an 
        integer <code>k</code>.</h3>

        <h3>Return the <code>k</code>th positive integer that is missing from this array.</h3>


        <h3><b>Example 1:</b></h3>

        <div class="example">
            <code class="code-block">
                <b>Input:</b> arr = [2,3,4,7,11], k = 5 <br>
                <b>Output:</b> 9 <br>
                <b>Explanation:</b> The missing positive integers are [1,5,6,8,9,10,12,13,...]. 
                The 5th missing positive integer is 9. <br><br>
            </code>
        </div>

        <h3><b>Example 2:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>Input:</b> arr = [1,2,3,4], k = 2 <br>
                <b>Output:</b> 6 <br>
                <b>Explanation:</b> The missing positive integers are [5,6,7,...]. The 2nd 
                missing positive integer is 6. <br><br>
            </code>
        </div><br>

        <h3><b>Constraints:</b></h3>
        <div class="example">
            <code class="code-block">
                <b>○</b> 1 <= arr.length <= 1000 <br>
                <b>○</b> 1 <= arr[i] <= 1000 <br>
                <b>○</b> 1 <= k <= 1000 <br>
                <b>○</b> arr[i] < arr[j] for 1 <= i < j <= arr.length <br>
            </code>
        </div>

        '''

tc_10 = [
    [[2,3,4,7,11], 5],
    [[1,2,3,4], 2],
    [[2, 3, 4, 5], 5],
    [[1, 2, 3, 4, 5, 6, 7, 8], 1],
    [[2, 4, 8, 10], 20],
    [[1, 2, 3, 4, 5], 10]
]
ans_10 = [
    9,
    6,
    9,
    9,
    24,
    15
]
ansof10 = '''
cnt = 0
i = 1
while True:
    if i not in arr:
        cnt += 1
    if cnt == k:
        print(i)
        break
    i+=1

'''