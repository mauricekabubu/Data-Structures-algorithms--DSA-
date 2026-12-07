# Python – Data Structures and Algorithms

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![DSA](https://img.shields.io/badge/Data_Structures_&_Algorithms-Problem_Solving-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Learning_In_Progress-success?style=for-the-badge)

Welcome to my Python Data Structures and Algorithms repository.

This directory contains my Python implementations of fundamental and advanced data structures, algorithms, and problem-solving techniques.

The goal is to build a strong foundation in computer science, understand algorithmic efficiency, improve logical thinking, and develop the ability to solve complex computational problems.

## 🎯 Objectives

- Master Python programming concepts used in DSA.
- Understand how different data structures work internally.
- Implement algorithms from scratch.
- Develop efficient problem-solving techniques.
- Analyze time and space complexity.
- Practice writing clean, reusable, and optimized Python code.
- Build a strong foundation for technical interviews and competitive programming.

## 📚 Learning Roadmap

### 01. Python Fundamentals for DSA

- Variables and Data Types
- Conditional Statements
- Loops
- Functions
- Recursion
- Lists and Tuples
- Dictionaries and Sets
- List Comprehensions
- Lambda Functions
- Iterators and Generators
- Classes and Objects
- Exception Handling

### 02. Algorithm Analysis

- Introduction to Algorithms
- Time Complexity
- Space Complexity
- Big-O Notation
- Big-Omega Notation
- Big-Theta Notation
- Best, Average, and Worst Cases
- Recursion Complexity

### 03. Arrays and Strings

- Array Operations
- Traversal
- Insertion and Deletion
- Searching
- Reversing Arrays
- Finding Minimum and Maximum
- Removing Duplicates
- String Manipulation
- Anagrams
- Palindromes
- Substrings and Subsequences

### 04. Linked Lists

- Singly Linked Lists
- Doubly Linked Lists
- Circular Linked Lists
- Insertion and Deletion
- Reversing a Linked List
- Detecting Cycles
- Finding the Middle Node
- Merging Linked Lists

### 05. Stacks and Queues

**Stacks**
- Stack Implementation
- Push and Pop
- Balanced Parentheses
- Expression Evaluation
- Monotonic Stacks

**Queues**
- Queue Implementation
- Circular Queues
- Deques
- Priority Queues
- Monotonic Queues

### 06. Hashing

- Hash Functions
- Dictionaries
- Sets
- Hash Tables
- Frequency Counting
- Collision Handling
- Two Sum
- Duplicate Detection

### 07. Searching and Sorting

**Searching**
- Linear Search
- Binary Search
- Recursive Binary Search
- Search in Rotated Sorted Arrays

**Sorting**
- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Heap Sort
- Counting Sort
- Radix Sort

### 08. Trees and Binary Trees

- Tree Fundamentals
- Binary Trees
- Binary Search Trees
- Tree Traversals
  - Inorder
  - Preorder
  - Postorder
  - Level Order
- Tree Height and Depth
- Lowest Common Ancestor
- AVL Trees
- Heaps
- Tries

### 09. Graphs

- Graph Representation
- Adjacency Lists
- Adjacency Matrices
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Dijkstra's Algorithm
- Bellman-Ford Algorithm
- Floyd-Warshall Algorithm
- Topological Sorting
- Minimum Spanning Trees
- Union-Find / Disjoint Set Union

### 10. Algorithmic Techniques

- Two Pointers
- Sliding Window
- Prefix Sums
- Difference Arrays
- Divide and Conquer
- Greedy Algorithms
- Backtracking
- Dynamic Programming
- Memoization
- Tabulation
- Bit Manipulation

### 11. Advanced Problem Solving

- Advanced Graph Algorithms
- Advanced Dynamic Programming
- Segment Trees
- Fenwick Trees (Binary Indexed Trees)
- Monotonic Queues and Stacks
- Shortest Path Problems
- Combinatorics
- Mathematical Algorithms

---

## 📁 Directory Structure

```text
Python/
│
├── 01_Fundamentals/
│   ├── variables.py
│   ├── functions.py
│   ├── recursion.py
│   └── classes.py
│
├── 02_Complexity_Analysis/
│
├── 03_Arrays/
│
├── 04_Strings/
│
├── 05_Linked_Lists/
│
├── 06_Stacks/
│
├── 07_Queues/
│
├── 08_Hashing/
│
├── 09_Searching/
│
├── 10_Sorting/
│
├── 11_Trees/
│
├── 12_Graphs/
│
├── 13_Greedy_Algorithms/
│
├── 14_Backtracking/
│
├── 15_Dynamic_Programming/
│
├── 16_Bit_Manipulation/
│
└── README.md
```

## 🧮 Big-O Complexity Reference

| Complexity | Description | Example |
|---|---|---|
| O(1) | Constant | Dictionary lookup (average case) |
| O(log n) | Logarithmic | Binary Search |
| O(n) | Linear | Array Traversal |
| O(n log n) | Linearithmic | Merge Sort |
| O(n²) | Quadratic | Bubble Sort |
| O(2ⁿ) | Exponential | Recursive subset generation |
| O(n!) | Factorial | Generating permutations |

## 🐍 Python Implementation Examples

**1. Linear Search – O(n)**

```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


numbers = [10, 20, 30, 40, 50]
print(linear_search(numbers, 30))
```

**2. Binary Search – O(log n)**

```python
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


numbers = [10, 20, 30, 40, 50]
print(binary_search(numbers, 40))
```

**3. Recursion – Factorial**

```python
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is undefined for negative numbers")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print(factorial(5))
```

## 📝 Problem-Solving Methodology

For every problem, I aim to follow these steps:

1. Understand the problem statement.
2. Identify inputs, outputs, and constraints.
3. Work through examples manually.
4. Develop a brute-force solution.
5. Identify opportunities for optimization.
6. Implement the solution in Python.
7. Test edge cases and boundary conditions.
8. Analyze time and space complexity.
9. Document the approach and lessons learned.

## 📊 Progress Tracker

- [ ] Python Fundamentals
- [ ] Complexity Analysis
- [ ] Arrays and Strings
- [ ] Linked Lists
- [ ] Stacks and Queues
- [ ] Hashing
- [ ] Searching and Sorting
- [ ] Trees and Binary Trees
- [ ] Graphs
- [ ] Greedy Algorithms
- [ ] Backtracking
- [ ] Dynamic Programming
- [ ] Bit Manipulation
- [ ] Advanced Algorithms

## ⚙️ Running Python Solutions

Ensure Python 3 is installed.

Check your Python version:

```bash
python --version
```

Run a solution:

```bash
python filename.py
```

No external libraries are required for the fundamental DSA implementations unless explicitly stated.

## 📌 Coding Principles

- Write readable and maintainable code.
- Prefer clear variable and function names.
- Understand the algorithm before implementing it.
- Avoid unnecessary built-in shortcuts when learning an algorithm from scratch.
- Include test cases.
- Document time and space complexity.
- Explore alternative solutions.
- Focus on understanding rather than memorizing.

## 🌱 Final Goal

To become proficient in problem-solving through Python, understand the underlying principles of algorithms and data structures, and develop the computational thinking required to build efficient software systems.

> Don't just solve the problem. Understand the problem, understand the algorithm, and understand