email = input("Enter your Email : ") 
k, j, d = 0, 0, 0

if len(email) >= 6:
    if email[0].isalpha():
        if ("@" in email) and (email.count("@") == 1):
            if (email[-4] == ".") ^ (email[-3] == "."):
                
                for i in email:
                    if i.isspace():
                        k = 1
                        break
                    elif i.isalpha():
                        if i == i.upper():
                            j = 1
                    elif i.isdigit():
                        continue
                    elif i in ["_", ".", "@"]:
                        continue
                    else:
                        d = 1
                        break

                # ***** Final Decision *****
                if k == 0 and j == 0 and d == 0:
                    print("✅ Your email is correct!")
                else:
                    print(" Invalid Email Format")

            else:
                print(" '.' position is not correct!")
        else:
            print(" Email must contain exactly one '@'")
    else:
        print(" Email should start with an alphabet!")
else:
    print(" Email must be at least 6 characters long!")
