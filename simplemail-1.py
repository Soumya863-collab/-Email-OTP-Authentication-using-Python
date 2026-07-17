#Email Automation
#OTP Authentication
import random
import math
import smtplib #simple mail transfer protocol library
digits="0123456789"
OTP=""
for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"is your otp"
msg=otp
s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("soumyatirunagari9@gmail.com","gcvo xktu hycd ivym")
user="soumyatirunagari9@gmail.com"
email=input("enter mail")
s.sendmail(user,email,msg)
while True:
    a=input("enter otp")
    if a==OTP:
        print("otp is correct")
    else:
        pritn("incorrect otp")
    
                
