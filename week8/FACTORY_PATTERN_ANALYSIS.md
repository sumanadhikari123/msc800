# Factory Design Pattern Analysis
## GitHub Repository: jameswcooper/Pythonpatterns - SimpleFactory (Pattern 5)

---

## Overview
The **Factory Design Pattern** is a creational pattern that provides an interface for creating objects without specifying their exact classes. Instead of directly instantiating concrete classes, clients request objects from a factory, which decides which concrete implementation to return based on given criteria.

---

## Implementation in SimpleFactory Code

### Key Components

#### 1. **Base Class (Namer)**
```python
class Namer():
    def __init__(self):
        self.last=""
        self.first=""
```
Serves as the parent class defining the common interface for all name-handling strategies.

#### 2. **Concrete Implementations**

**FirstFirst** - Handles names in "First Last" format:
```python
class FirstFirst(Namer):
    def __init__(self, namestring):
        super().__init__()
        i = namestring.find(" ")    # find space between names
        if i > 0:
            names = namestring.split()
            self.first = names[0]
            self.last = names[1]
        else:
            self.last = namestring
```

**LastFirst** - Handles names in "Last, First" format:
```python
class LastFirst(Namer):
    def __init__(self, namestring):
        super().__init__()
        i = namestring.find(",")  # find comma between names
        if i > 0:
            names = namestring.split(",")
            self.last = names[0]
            self.first = names[1]
        else:
            self.last = namestring
```

#### 3. **The Factory Class (NamerFactory)**
```python
class NamerFactory():
    def __init__(self, namestring):
        self.name = namestring
    
    def getNamer(self):
        i = self.name.find(",")  # if it finds a comma
        if i > 0:
            return LastFirst(self.name)   # get the LastFirst class
        else:
            return FirstFirst(self.name)  # else get the FirstFirst
```
**Purpose:** Encapsulates the decision logic. The factory examines the input (presence of comma) and returns the appropriate `Namer` subclass instance.

---

## Usage Example

**From Builder class:**
```python
def compute(self):
    name = self.entry.get()  # get the name string
    
    # get the Namer Factory and then the namer class
    namerFact = NamerFactory(name)  # instantiate factory
    namer = namerFact.getNamer()    # factory decides which class to return
    
    # get the names and display them
    self.frname.insert(0, namer.first)
    self.lname.insert(0, namer.last)
```

---

## Sample Code Outcome

When users enter names via the UI:
- **Input:** `"John Smith"` → **Output:** `First: John, Last: Smith` (uses `FirstFirst`)
- **Input:** `"Smith, John"` → **Output:** `First: John, Last: Smith` (uses `LastFirst`)
- **Input:** `"Einstein"` → **Output:** `First: (empty), Last: Einstein` (falls back gracefully)

The factory transparently handles both formats without the client needing to know which concrete class is being used.

---

## Design Pattern Benefits in This Implementation

| Benefit | Example |
|---------|---------|
| **Decoupling** | Client code calls `factory.getNamer()` without importing `FirstFirst` or `LastFirst` directly |
| **Flexibility** | Adding a new name format (e.g., `MiddleInitial` class) only requires adding logic to the factory—no client changes |
| **Single Responsibility** | Factory handles object creation; concrete classes handle parsing |
| **Testability** | Can test `FirstFirst` and `LastFirst` independently |

---

## Pattern Characteristics Demonstrated

✅ **Simple Factory** (not Abstract Factory)  
✅ **Conditional Logic** determines which class to instantiate  
✅ **Encapsulation** of creation logic  
✅ **Return Type** is the base class (`Namer`)  
✅ **Runtime Decision** based on input parameter (presence of comma)

---

## Conclusion

The SimpleFactory pattern in this code elegantly separates object creation from usage. By delegating instantiation to `NamerFactory`, the code remains maintainable, extensible, and loosely coupled. This is ideal for scenarios where multiple algorithms or implementations exist and selection occurs at runtime.

---

**Repository:** https://github.com/jwcnmr/jameswcooper/tree/main/Pythonpatterns/5.%20SimpleFactory  
**Key Files:**
- `NamerConsole.py` (console-based demo)
- `NameUi.py` (Tkinter GUI demo)
- `Cocoon.py` (another factory example)
