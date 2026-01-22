#KON BANEGA CROREPATI
import random
import time

question = [
    {"question": "who discovered mohenjo-daro?","options":["A.Rakhaldas benarjee","B.Kumargupt pratham","C. Chanakya","D. Samudra gupta"],"answer": "A", "money": 1000},
    {"question": "Largest site of indus valley civilization?","options":["A.Harappa","B.Lothal","C.dholavira","D. Rakhigarhi"], "answer": "C", "money": 2000},
    {"question": "Where did budhdha deleivered his first sermon?","options":["A.Vaishali","B. Sarnath","C.Swarn mandir","D. Gurugram"], "answer": "B", "money": 5000},
    {"question": "where was mahavira born?","options":["A.Vaishali","B. Sarnath","C.Swarn mandir","D. Gurugram"], "answer": "A", "money": 10000},
    {"question": "who founded Nalanda university?","options":["A.Rakhaldas benarjee","B.Kumargupt pratham","C. Chanakya","D. Samudra gupta"],"answer": "B", "money": 20000},
    {"question": "who was the chief minister of chandra gupta maurya?","options":["A.Rakhaldas benarjee","B.Kumargupt pratham","C. Chanakya","D. Samudra gupta"],"answer": "C", "money": 40000},
    {"question": "who was the famous ruler of Gupta dynasty?","options":["A.Rakhaldas benarjee","B.Kumargupt pratham","C. Chanakya","D. Samudra gupta"],"answer": "D", "money": 80000},
    {"question": "which book is written by kautilya ?","options":["A.History","B. Arthshastra","C.Geography","D.politics"],"answer": "A", "money":160000 },
    {"question":"which vitamin help in blood clotting?","options":["A.vit.A","B.vit.B","C.vit.K","D.vit.C"],"answer": "C", "money":320000 },
    {"question":"SAARC was stabilized in?","options":["A.1985","B.1996","C.2006","D.1949"],"answer": "A", "money":640000 },
    {"question":"BRICS was stabilized in?","options":["A.1985","B. 1960","C.2006","D.1975"],"answer": "C", "money":1250000 },
    {"question":"NATO was stabilized in?","options":["A.1985","B. 1960","C.2006","D.1949"],"answer": "D", "money":2500000 },
    {"question":"OPEC was stabilized in?","options":["A.1985","B. 1960","C.2006","D.1949"],"answer": "B", "money":5000000 },
    {"question":"ASEAN was stabilized in?","options":["A.1985","B. 1960","C.1967","D.1949"],"answer": "C", "money":10000000 },
    {"question":"G-20 was stabilized in?","options":["A.1985","B. 1999","C.2006","D.1949"],"answer": "B", "money":70000000 },
]    
level = [0,1000,2000,5000,10000,20000,40000,80000,160000,320000,640000,1250000,2500000,5000000,10000000,70000000]
def play_game():
    name = input("enter your name: ")
    print(name)
    print(f"\nWelcome to kon banega crorepati,{name}!")
    time.sleep(1)     
    current_money = 0    
    for i,q in enumerate(question):
        print(f"Question for Rs.{q['money']}: {q['question']}")   
        for option in q['options']:
            print(f"| {option}")
        user_answer = input("enter your otion (A,B,C,or D) or 'Q' to quit: ").upper()
        if user_answer == 'Q':
            print(f"\nYou chose to quit! your total winning amoun is Rs. {current_money}.")
            break
        elif user_answer == q['answer']:
            print("correct answer!")
            current_money += q['money']
            print(f"you have won Rs. {current_money} so far.")
        else:
            print(f"Wrong Answer! The correct answer was{q['answer']}.")
            final_winnings = level[i]
            print(f"you take home Rs. {final_winnings}.")
            break
    else:
        print(f"\n Congratulations! you have answered all question correctly and won the grand prize of Rs.{current_money}!")
if __name__ == "__main__":
    play_game()    
    
