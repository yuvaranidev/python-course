# Yuvarani 28.12.26 Assignment-02

# step 1 - INPUT

bill_amount=float(input("enter your bill amount:"))
tip_percent=float(input("enter you tip percentage:"))
people=int(input("enter the number of people:"))

# step2 - PROCESS

tip_amount=bill_amount * tip_percent/100
total=bill_amount+tip_amount
per_person=total/people 

# step3 - OUTPUT

print("******YUVA RESTAURANT BILL RECEIPt******")
print(f'{'Bill amount':<15}= ₹{bill_amount:.2f}')
print(f'{'Tip amount':<15}= ₹{tip_amount:.2f}')
print(f'{'Total amount':<15}= ₹{total:.2f}')
print('-'*28)
print(f'{'Amount Per Person':>10}= ₹{per_person:.2f}')
print("THANKYOU, VISIT AGAIN--!")
