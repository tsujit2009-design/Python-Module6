# 🐍 Python OOP: Encapsulation with Private Members

## 🎯 AIM

To implement **Encapsulation** in Python by defining a class `Rectangle` with **private member variables** `__length` and `__breadth`.

---

## 🧠 ALGORITHM

1. **Define the Class**:
   - Create a class `Rectangle` with two private attributes: `__length` and `__breadth`.

2. **Initialize Variables**:
   - Use the `__init__()` constructor to set initial values for `__length` and `__breadth`.

3. **Print Values**:
   - Display the private variables from within the class to demonstrate access.

4. **Instantiate the Object**:
   - Create an object of the `Rectangle` class to trigger the constructor.

---

## 💻 Program

Source file: [Question-2.py](Question-2.py)

```python
class Rectangle:
    def __init__(self, length=10, breadth=6):
        self.__length = length
        self.__breadth = breadth
        print("Length:", self.__length)
        print("Breadth:", self.__breadth)


rect = Rectangle()
```

## Output

![Question-2 Output](screenshots/Question-2.png)

## Result

Thus, the Python OOP program demonstrating encapsulation using private attributes in class `Rectangle` was executed and verified successfully.
