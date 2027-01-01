# 2) დაატრიალეთ for ციკლი 0 დან 38 ის ჩათვლით და გამოიტანე თითოეული რიცხვი ტერმინალში 
for i in range(39):
    print(i)
# 3) დაატრილეთ for ციკლი 30 დან 40 მდე და გამოიტანე თითოეული რიცხვი ტერმინალში
for i in range(30,40):
    print(i)
# 4) დაატრიალეთ for ციკლი 12 იდან 120 მდე და გამოიტანე თითოეული რიცხვი ტერმინალში
for i in range(12,120):
    print(i)
# 5) დაატრიალეთ for ციკლი და გამოიტანეთ თქვენი სახელი 18 ჯერ.
user=input("your name : ")
for i in range(18):
    print(user)
# 6) დაატრიალეთ for ციკლი 10 დან 100 მდე 3 step ის გამოტოვებით და გამოიტანეთ თითოეული რიცხვი ტერმინალში
for i in range(10,100,3):
    print(i)
# 7) ტერმინალში გამოიტანეთ თქვენი საყვარელი ხილის სახელი 30 ჯერ და თან დანომრეთ, მიიღეთ ქვემოთ მოცემულის ნაირი შედეგი

# 1 ფორთოხალი
# 2 ფორთოხალი
# 3 ფორთოხალი
# 4 ფორთოხალი
# 5 ფორთოხალი
# .... 
# ....
# ....
# 30 ფორთოხალი
fruit=input("your favorite fruit: ")
for i in range(1,31):
    print(i,fruit)
    i+=1




# 7) მომხმარებელს შემოატანინეთ მისი ასაკი 13 ჯერ გამოიყენე for loop
age=input("your age: ")
for i in range (13):
    print(age)

# 8) გამოიტანეთ თქვენი სხელი 10 ჯერ while loop ის გამოყენებით
number=1
while number <=10 :
    print("saba")
    number+=1
# 9) დაითვალეთ 0 დან 24 მდე გამოიყენეთ while loop
num=1
while num <= 24 :
    print(num)
    num+=1 
# 10) იმუშაოვეთ ბევრი for და while loop ებზე მოიყვანეთ თქვენით მაგალითები სურვილისამებრ
for i in range (0,100,2):
    print(i)

for i in range (1,100,2):
    print(i)

na=input("name: ")
for i in range(12):
    print(na)


number=10

while number >0 :
    print(number)
    number-=1
