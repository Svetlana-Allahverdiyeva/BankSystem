# 🏦 Bank Management System

A Python-based **Bank Management System** developed using Object-Oriented Programming (OOP) principles. This project allows users to create bank accounts, manage balances, perform transactions, and make payments through a console-based interface.

---

## 📌 Project Overview

The Bank Management System provides basic banking operations through a menu-driven application.

The project demonstrates practical implementation of:

- Object-Oriented Programming (OOP)
- Encapsulation
- Inheritance
- Polymorphism
- Data Classes
- Static Methods
- Class Methods
- Exception Handling
- Modular Programming

---

## 📁 Project Structure

```text
BankSystem/
│
├── models/
│   ├── bankAccount.py
│   └── transaction.py
│
├── payments/
│   └── payment.py
│
├── services/
│   └── bankService.py
│
├── main.py
│
└── README.md
```

---

## ⚙️ Features

### 1. Bank Account Management
- Create a new bank account.
- Display all bank accounts.
- Check account balance.
- Change the bank name.
- Display the total number of accounts.

### 2. Transaction Management
- Deposit money into an account.
- Withdraw money from an account.
- View transaction history.
- Validate transaction amounts.
- Prevent withdrawals exceeding the available balance.

### 3. Payment System
- Cash Payment
- Card Payment
- Different payment implementations using polymorphism.

### 4. Input Validation and Error Handling
- Validate account information.
- Prevent invalid and negative amounts.
- Handle incorrect data types.
- Handle invalid menu selections.
- Use `try-except` for exception handling.

---

## 🧩 OOP Concepts

| Concept | Implementation |
|---|---|
| Encapsulation | Managing bank account information |
| Inheritance | CashPayment and CardPayment inherit from Payment |
| Polymorphism | Different implementations of the `pay()` method |
| DataClass | Transaction model |
| Static Method | `validateAmount()` |
| Class Method | `changeBankName()` and `showAllAccountCount()` |

---

## 🚀 Getting Started

### Requirements
- Python 3.x
- Visual Studio Code or another Python IDE

### Run the Project

1. Clone the repository:

```bash
git clone https://github.com/Svetlana-Allahverdiyeva/BankSystem.git
```

2. Open the project directory:

```bash
cd BankSystem
```

3. Run the application:

```bash
python main.py
```

---

## 🖥️ Application Menu

```text
========== ABB BANK SYSTEM ==========

1. Create Bank Account
2. Show All Accounts
3. Deposit
4. Withdraw
5. Show Balance
6. Show Transactions
7. Change Bank Name
8. Show Total Account Count
9. Make Payment

0. Exit

======================================
```

---

## 🛠️ Technologies Used

- **Python** – Main programming language
- **OOP** – Object-Oriented Programming
- **Dataclasses** – Transaction data management
- **Exception Handling** – Error management

---

## 📝 Note

This project is developed for educational purposes to practice Python programming and Object-Oriented Programming concepts.

Account and transaction data are stored in memory during program execution and are not persisted after the application is closed.

---

**Developed with Python 🐍**