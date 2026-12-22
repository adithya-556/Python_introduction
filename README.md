# Day 2 — Part 1

## Topic 1: Introduction to Python

Python is a high-level, general-purpose, dynamically typed, multi-paradigm programming language known for its simple and readable syntax.

File extension: .py

Official website: https://www.python.org/

### Important characteristics

- High-level: Abstracts hardware-level details and provides readable syntax.
- General-purpose: Supports various software development tasks.
- Dynamically typed: Object types are determined at runtime.
- Multi-paradigm: Supports procedural, object-oriented and functional programming styles.
- Open-source: Source code is publicly available.
- Interpreted execution: CPython compiles source code into bytecode and executes it through its virtual machine.

### Why Python?

- Simple and readable syntax.
- Requires less code for many common tasks.
- Supports rapid application development.
- Provides extensive libraries and frameworks.
- Widely used in artificial intelligence and automation.

### Python career applications

1. Full Stack Development.
2. Artificial Intelligence and Machine Learning.
3. Generative AI and Large Language Models.
4. AI Agents and Automation.
5. Data Science and Data Analytics.

### Python execution process

Source Code → Compilation → Bytecode → Python Virtual Machine → Output.

### Dynamic typing example

a = 10 (Integer)

b = "Adithya" (String)

c = 10.5 (Float)

Python determines the types of these objects at runtime without requiring explicit variable type declarations.

### Conclusion

Python is a versatile programming language that enables developers to solve real-world problems and build software, web applications, AI systems and automation solutions.
# Day 2 — Part 1

## Topic 2: History, Features and Applications of Python

### History of Python

Python was developed by Guido van Rossum at CWI in the Netherlands. Development started in December 1989, and the first public version was released in 1991.

Python was named after the British comedy series Monty Python's Flying Circus.

Important milestones:

- 1989: Python development started.
- 1991: Python 0.9.0 released.
- 1994: Python 1.0 released.
- 2000: Python 2.0 released.
- 2008: Python 3.0 released.
- 2020: Python 2 reached its end of life.

Python 3 is recommended for modern software development.

### Features of Python

1. Simple and readable syntax.
2. High-level and general-purpose language.
3. Dynamically typed.
4. Supports multiple programming paradigms.
5. Open-source.
6. Automatic memory management.
7. Cross-platform support.
8. Extensive standard library.
9. Large third-party package ecosystem.
10. Extensible and embeddable.

### Standard Library and Third-Party Packages

The standard library contains modules included with Python, such as math, os, json, datetime and sqlite3.

Third-party packages are developed separately and can commonly be installed using pip. Examples include NumPy, Pandas, Django and TensorFlow.

### Advantages

- Easy to learn and maintain.
- Rapid application development.
- Extensive libraries and frameworks.
- Large developer community.
- Cross-platform compatibility.
- Strong AI, ML and automation ecosystem.

### Limitations

- Slower execution for some CPU-intensive operations compared to native compiled languages.
- Relatively higher memory consumption in some applications.
- Less commonly used for native mobile application development.
- Some type errors are detected only during execution.
- Limited suitability for hard real-time systems.

### Real-World Applications

1. Web Development: Django, Flask and FastAPI.
2. Artificial Intelligence and Machine Learning: Scikit-learn, TensorFlow and PyTorch.
3. Data Science: NumPy, Pandas and Matplotlib.
4. Generative AI: LLMs, RAG systems and AI agents.
5. Automation: Scripts, automated reports and workflows.
6. Cybersecurity: Security testing and network monitoring.
7. Cloud Computing and DevOps: Infrastructure and deployment automation.

### Conclusion

Python is a versatile programming language with extensive library support. Its simplicity, flexibility and ecosystem make it suitable for full stack development, artificial intelligence, data science and automation.
# Day 2 — Part 1

## Topic 3: Python Environment Verification

A Python development environment consists of the Python interpreter, source code editor, development extensions, package installer and terminal.

### Components

- Python Interpreter: Processes and executes Python programs.
- VS Code: Source code editor used to develop applications.
- PATH: Environment variable containing directories searched for executable programs.
- pip: Python package installer.
- Pylance: Provides IntelliSense, code suggestions and type checking.
- Python Debugger: Helps identify and resolve programming errors.
- Terminal: Command-line interface used to execute commands and programs.

### Important Verification Commands

| Command | Purpose |
|---|---|
| python --version | Verify Python version |
| py --version | Verify default Python launcher version |
| py -0p | List registered Python installations |
| where python | Locate Python executables |
| python -m pip --version | Verify pip |
| python -m pip list | List installed packages |
| code . | Open current folder in VS Code |
| python filename.py | Execute a Python file |

### Interpreter Selection

Open VS Code → Ctrl + Shift + P → Python: Select Interpreter → Select Python 3.12.

### Best Practices

- Verify Python before installing packages.
- Select the correct interpreter.
- Maintain organized topic-wise folders.
- Use meaningful Python filenames.
- Prefer python -m pip for package management.
- Avoid unnecessary package installations.

### Conclusion

A correctly configured Python development environment enables developers to write, execute, test and debug Python programs efficiently.
# Day 2 — Part 1

## Topic 4: First Python Program

### Hello World Program

```python
print("Hello World")
```

Output: Hello World

The print() function is a built-in Python function used to display values on the standard output.

### Syntax

```python
print(value1, value2, sep=" ", end="\n")
```

- Values: Information to be displayed.
- sep: Separator between multiple values. Default is a space.
- end: Characters printed at the end. Default is a newline.

### Examples

```python
print("Hello Python")
print(10 + 20)
print("Python", "AI", sep=" - ")
print("Hello", end=" ")
print("World")
```

### Escape Sequences

- \n: Newline.
- \t: Horizontal tab.
- \\: Backslash.
- \": Double quotation mark.
- \': Single quotation mark.

### Python Execution Modes

1. Interactive Mode: Executes instructions immediately using the Python interactive prompt.
2. Script Mode: Executes instructions stored in a Python source file with the .py extension.

Command to execute a Python file:

```text
python filename.py
```

### Important Points

- Python is case-sensitive.
- Text values are represented using quotation marks.
- Mathematical expressions can be evaluated inside print().
- Multiple values can be displayed using a single print() function.
- The sep and end parameters control output formatting.
- Built-in functions are available without importing additional modules.

### Conclusion

The print() function is a fundamental Python function used for displaying information, evaluating expressions and formatting program output.
# Day 2 — Part 1

## Topic 5: Python Syntax and Indentation

### Syntax

Syntax is a set of grammatical rules that defines how programs must be written in a programming language. Violating these rules can result in a SyntaxError.

### Basic Syntax Rules

1. Python is case-sensitive.
2. Strings must be enclosed in appropriate quotation marks.
3. Function calls use parentheses.
4. Statements generally end with a newline.
5. Compound statement headers end with a colon.
6. Indentation is used to define code blocks.
7. Semicolons are generally unnecessary.

### Case Sensitivity

Python distinguishes uppercase and lowercase letters. For example, name, Name and NAME represent three different identifiers.

### Statements and Expressions

A statement is an instruction executed by Python.

Example: a = 10

An expression is a combination of values, variables, operators or function calls that evaluates to a value.

Example: 10 + 20

### Indentation

Indentation refers to whitespace at the beginning of a line of code. Python uses indentation to identify code blocks.

PEP 8 recommends four spaces per indentation level.

Example:

```python
age = 20

if age >= 18:
    print("Eligible")

print("Program completed")
```

### Code Blocks

A code block is a group of related statements. Statements within the same block must have consistent indentation.

### Nested Indentation

A code block inside another code block is called a nested code block.

Recommended indentation levels:

- Level 0: 0 spaces.
- Level 1: 4 spaces.
- Level 2: 8 spaces.
- Level 3: 12 spaces.

### Common Errors

- SyntaxError: Violation of Python syntax rules.
- IndentationError: Incorrect or inconsistent indentation.
- TabError: Inconsistent use of tabs and spaces in indentation.
- NameError: Referencing a name that has not been defined.

### Best Practices

- Use four spaces per indentation level.
- Avoid mixing tabs and spaces.
- Use meaningful names.
- Maintain consistent code formatting.
- Remember colons after compound statement headers.
- Use proper capitalization.

### Conclusion

Python syntax and indentation are essential for writing valid, readable and maintainable programs. Indentation is not merely a formatting convention in Python; it determines the structure of code blocks.