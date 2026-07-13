'''A website only allows a user to log in if all of the following conditions are true:
The user is at least 18 years old.
The email has been verified.
The account is not locked.

Input
age
email_verified
account_locked

Example:

22
true
false
Output
Login successful

Otherwise:

Login denied'''

age = 22
email_verified = True
account_locked = False

if (age < 18):
    print("Login denied")
else:
    if (email_verified is True):
        if (account_locked is False):
            print("Login successful")
        else:
            print("Login denied")
    else:
        print("Login denied")


