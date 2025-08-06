'''
@author omar abushalfeh
Description: This app is made for everyone's use. It is not for sale or manipulation — it is purely for practice.
'''
class question:
    def __init__(self, acronym, readas, moreInfo):
        self.acronym = acronym
        self.readas = readas
        self.moreInfo = moreInfo

    def getAcronym(self):
        return self.acronym

    def getReadas(self):
        return self.readas

    def getMoreInfo(self):
        return self.moreInfo

    def __str__(self):
        return self.acronym + ": " + self.readas + "\n " + self.moreInfo +"\n"

questions = []

def importData():
    with open ("acronyms.txt", 'r') as file:
        while True :
            i=0
            acronym = file.readline().strip()
            #print(acronym)
            if acronym == "":
                break

            readas = file.readline().strip()
            moreInfo= file.readline().strip()
            questions.append(question(acronym, readas, moreInfo))
            file.readline()
          #  print( questions[i].__str__())
           # i = i + 1

import random
def menu():
    print(questions[0].getReadas())
    score=0
    print("Welcome to Quiz")
    print("to Desplay score press s")
    entery = input("Hello to start prease press enter, to exit press z :\n")
    questionsCount = 0
    while entery != 'z':
        question1 = random.choice(questions)
        print("what is " + question1.getAcronym() + "?")
        total_items = 4
        rand = random.randint(1,4)
        one = "1- "
        two = "2- "
        three = "3- "
        four = "4- "
        if rand == 1:
            one = one+ question1.readas
            two= two + (random.choice(questions).getReadas())
            three = three + (random.choice(questions).getReadas())
            four = four + (random.choice(questions).getReadas())
        elif rand == 2:
            one = one + (random.choice(questions).getReadas())
            two = two + question1.getReadas()
            three = three + (random.choice(questions).getReadas())
            four = four + (random.choice(questions).getReadas())
        elif rand == 3:
            one = one + (random.choice(questions).getReadas())
            two = two + (random.choice(questions).getReadas())
            three = three + question1.getReadas()
            four = four + (random.choice(questions).getReadas())
        elif rand == 4:
            one = one + (random.choice(questions).getReadas())
            two = two + (random.choice(questions).getReadas())
            three = three + (random.choice(questions).getReadas())
            four = four + question1.getReadas()

        #print chosises
        print(one)
        print(two)
        print(three)
        print(four)
        choise = input("chose 1 , 2 , 3 , 4  or z to exit  :\n")
       #testing print(rand)
        questionsCount += 1
        if choise == 'z':
            print('quiting')
            break
        elif choise == str(rand):
                score+=1
                print("✅ Correct Answer !!!! score is" ,score,"\\", questionsCount)
                print("ℹ️ More info : " + question1.getMoreInfo())
                print("\n")

        else :
            print("❌ Wrong answer score is",score,"\\", questionsCount+1)
            print("✅ Correct answer was : \n " + question1.__str__())
            print("\n")



if __name__ == "__main__":
    importData()
    menu()


