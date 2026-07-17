# -Email-OTP-Authentication-using-Python
# Email OTP Authentication using Python

## 📌 Project Overview

The **Email OTP Authentication System** is a Python-based command-line application that demonstrates how One-Time Password (OTP) verification can be implemented using email services. The project automatically generates a random six-digit OTP, sends it to the user's email using Gmail's SMTP server, and verifies the OTP entered by the user.

This project introduces the fundamentals of email automation, random OTP generation, secure user verification, and SMTP-based email communication. It is an ideal beginner-level project for understanding authentication systems that are widely used in banking applications, e-commerce platforms, social media websites, educational portals, and other secure online services.

The application uses Python's built-in libraries to generate a random OTP, establish a secure SMTP connection, send emails, and validate the OTP entered by the user.

---

# 🎯 Objectives

- Learn how OTP authentication works.
- Understand email automation using Python.
- Generate secure random OTPs.
- Send emails using Gmail SMTP.
- Verify user identity using OTP validation.
- Practice Python programming with real-world applications.

---

# ✨ Features

- 🔐 Generates a random 6-digit OTP.
- 📧 Sends OTP directly to the user's email.
- 📩 Uses Gmail SMTP server for email delivery.
- ✅ Verifies the OTP entered by the user.
- 🔄 Allows OTP validation through user input.
- 💻 Simple command-line interface.
- ⚡ Lightweight and beginner-friendly implementation.

---

# 🛠 Technologies Used

- Python 3
- SMTP (Simple Mail Transfer Protocol)
- Gmail SMTP Server
- Random Module
- Math Module

---

# 📂 Project Structure

```
email-otp-authentication/
│
├── simplemail-1.py
└── README.md
```

---

# 📖 Project Workflow

The application performs the following steps:

1. Generates a random six-digit OTP.
2. Establishes a secure connection with Gmail SMTP Server.
3. Logs into the sender's email account.
4. Sends the generated OTP to the recipient's email address.
5. Prompts the user to enter the received OTP.
6. Compares the entered OTP with the generated OTP.
7. Displays whether the authentication is successful or failed.

---

# ⚙ Working Process

## Step 1 – OTP Generation

The system randomly generates a secure six-digit numerical OTP.

Example:

```
483271
```

---

## Step 2 – Email Authentication

The program connects to Gmail's SMTP server using:

- SMTP Server
- Port Number
- Sender Email
- App Password

---

## Step 3 – Sending Email

After successful login, the generated OTP is automatically sent to the recipient's email address.

---

## Step 4 – OTP Verification

The user enters the received OTP.

If both OTPs match:

```
OTP is Correct
```

Otherwise:

```
Incorrect OTP
```

---

# ▶️ How to Run

### Requirements

- Python 3.x
- Internet Connection
- Gmail Account
- Gmail App Password

---

### Installation

Clone the repository

```bash
git clone https://github.com/yourusername/email-otp-authentication.git
```

Navigate into the project folder

```bash
cd email-otp-authentication
```

Run the application

```bash
python simplemail-1.py
```

---

# 📋 Sample Output

```
Enter Email:
example@gmail.com

OTP Sent Successfully

Enter OTP:
483271

OTP is Correct
```

---

# 📚 Python Concepts Used

- Variables
- Strings
- Loops
- Conditional Statements
- Random Number Generation
- SMTP Library
- User Input
- Email Automation
- Authentication Logic

---

# 🔐 Security Note

This project is intended for educational purposes.

For production applications:

- Do not hardcode email credentials.
- Store credentials using environment variables.
- Encrypt sensitive information.
- Generate OTP expiration time.
- Limit OTP attempts.
- Use secure authentication libraries.

---

# 🚀 Future Improvements

This project can be enhanced by adding:

- OTP Expiration Timer
- Resend OTP Feature
- Graphical User Interface (Tkinter)
- Email Templates
- SMS OTP Support
- Database Integration
- User Registration System
- Login Authentication
- Password Reset Functionality
- Multi-factor Authentication (MFA)
- Flask or Django Web Version
- OTP Encryption
- Logging and Error Handling

---

# 🎓 Learning Outcomes

After completing this project, you will understand:

- Email Automation using Python
- SMTP Protocol
- OTP Authentication
- Secure User Verification
- Python Standard Libraries
- Real-world Authentication Systems
- Command-Line Application Development

---

# 📄 License

This project is developed for educational and learning purposes. It can be modified and extended for personal practice and academic projects.

---

## 👨‍💻 Author

Developed using **Python** to demonstrate Email OTP Authentication and SMTP-based Email Automation as a beginner-friendly cybersecurity and authentication project.
