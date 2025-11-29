# Check-validate-E-mail-address-using-python

This project is a simple Python program that validates user-entered email addresses based on custom rules.
It ensures that the email format follows basic correctness, such as starting with an alphabet, containing exactly one @, and ending with a valid domain format.

---

# Features

✔ Validates email entered by the user
✔ Checks multiple criteria such as:

Minimum length (≥ 6 characters)

Email must start with an alphabet

Must contain exactly one @

.com, .in or other extensions must be in the correct position (email[-3] or email[-4])

No spaces allowed

Only allowed special characters: @, _, .

No uppercase letters allowed

 Displays a confirmation message if the email is correct

 ---

# Program Logic

The program works by:

Asking the user to enter an email address

Checking each condition one by one

Looping through each character to validate allowed symbols

If all conditions pass → prints:

✅ Your email is correct!

Otherwise → prints specific error messages.

---

# Example Output
Enter your Email : example@gmail.com
✅ Your email is correct!

Enter your Email : abc@@gmail.com
❌ Email must contain exactly one '@'

Enter your Email : 12mail@gmail.com
❌ Email should start with an alphabet!

---

# Future Improvements

🔹 Add Regex-based validation
🔹 Create a GUI using Tkinter
🔹 Convert into a reusable Python function

---

# Author

Akshay Kumar
Python Beginner & Learner 🚀
