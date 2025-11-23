# so tonight ill be making a simple bmi calculator were i messagure you body weight and height
#  and it will calculate your bmi # this is project # 1

print("Welcome to the BMI Calculator were ill be calculating you body mass index")
print("but first i will need some infotmation from you")
print('lets get ittttttttt LETS GO!')


print('====================================================================================================================')

print('to find you height in meters you can either do one of the following:' 
      '\n1. if you know your height in centimeters divide it by 100' 
      '\n2. you can multply you inches in your height by 0.0254 for example mine is 5\'8\' ill do 8 x 0.0254 to get 0.2032 save that number write it down how every you wanna do it i really dont care just SAVE IT' \
      '\n3.then you\'ll' 'multiply the left number your feet mine is 5 so multply 5 by 0.3048 to get me 1.524' 
      '\n4.then you add the two numbers together to get your height in meters' 
      )

print('same with your mass but its much more quicker anmd easier to do just multply your weight in pounds by 0.453592 to get your weight in kilograms')

age = int(input("Please enter your age: "))
height = float(input('Enter your height in meters:'))
mass = float (input("Please enter your weight in kilograms: "))

bmi = (mass / height ** 2) 

print(f' Your bmi is {bmi}') #returning you weight in bmi 
 
 # if statment to determine your weight status based on you bmi conversion 
if bmi < 18.5: # if your bmi is less than 18.5 return underweight
    print('Your babyweight lol nah fr your underweight')
elif 18.5 <= bmi < 24.9: # if you bmi is more then 18.5 but less than 24.9 return normal weight 
    print('Your weight is normal ') 
elif 25 <= bmi < 29.9: # if your bmi is more than or equal 25 but less than 29.9 return overweight 
    print('Your are overweight')
elif 30 <= bmi < 34.9: # if you bmi is more than or equal to 30 but less than 34.9 return your class 1 obese 
    print('Your obese class 1')
elif 35 <= bmi < 39.9: # if your bmi is more than or equal to 35 but less than 39.9  return your obese class 2
    print('Your obese class 2 yikes')
else : # and if you are anything above that which is 40 were returning severly obesed
    print('Your severely obese class 3 oh no')
print('====================================================================================================================')
print('Thank you for using my BMI calculator have a great day!')



# this is the end of the project its alright i rate it personally a cool 6.5/10 just wanted to make something quick simple and easy to build more 
# but in the further future i would like to make it so i can convert the heights and weight to meters and kilograms my self and add a frontend and a full crud backend
# where i can log in and creat accounts and so on and so forth but for now this is all i hoped you enjoyed it leave a rating in the comments i would truly be appreciative .
# and for it to tell you about healthy eating and working out and were your supposed to be for your age and height