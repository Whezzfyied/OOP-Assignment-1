 # Smartphone Class 📱

## Overview
This project is part of my **Python OOP assignment**.  
It demonstrates how to design a class with attributes, methods, constructors, inheritance, and polymorphism.

---

## Features
- Defines a `Smartphone` base class with attributes like `brand`, `model`, and `battery`.
- Includes methods such as:
  - `call(number)` – simulate calling a number
  - `charge(amount)` – increase battery level
  - `check_battery()` – display battery status
- Implements inheritance:
  - `Smartphone` → `GamingPhone` (child class with extra features)

---

## Example Usage
```python
phone1 = Smartphone("Samsung", "Galaxy S24")
print(phone1.call("123-456-789"))
print(phone1.charge(20))

gaming_phone = GamingPhone("Asus", "ROG Phone 8")
print(gaming_phone.play_game("PUBG Mobile"))
