#email
#username
#domain

#chat@krish.com

email =input("Enter your email: ")
print(email)
Email =email.strip().lower()

print("Email:", Email)

print("Username:", Email[:Email.index("@")])

print("Domain:", Email[Email.index("@") + 1:])