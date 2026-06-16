class lessAgeError(Exception):            
                 "raised when age is less than five "
                 pass
class PhError(Exception):
                 "raised when phno digits are invalid"
                 pass
class invalidCVV(Exception):
            pass
class NoOfDigitsError(Exception):
            "raised when number of digits in card number are less than or grater than 12 digits"
            pass
class AvailableBuses:
    def __init__(self):
        print("="*80) 
        print(" "*20+"WELCOME TO BUS TICKET BOOKING SYSTEM") 
        print("="*80) 
        print('From city: Hyderabad ')
        print('To city: Chennai')
        print('Date : 22/08/2025')
        print(" "*24+"*"*8+"AVAILABLE BUSES"+"*"*8+" "*24)
        self.header=['Code','Type','Price','Operator Name','Seats']
        self.data=[
            [1,'Sleeper',1500,'sri venkateshwara travels',35],
            [2,'AC',1000,'Kaveri Tours and Travels',45],
            [3,'AC',1100,'Sri Veerabadhra travels',45],
            [4,'Non-AC',750,'Orange Tours and Travels',55]
        ]
        print(f"{self.header[0]:<10} {self.header[1]:<10} {self.header[2]:<10} {self.header[3]:<35} {self.header[4]:<40}")
        print("-"*80)
        for row in self.data:
            print(f"{row[0]:<10} {row[1]:<10} {row[2]:<10} {row[3]:<35} {row[4]:<40}")
    def SelectBus(self):
        self.Code=int(input('Enter the Code of The Bus: '))
        print("\nSelected Bus")
        print("-"*50)
        print(self.data[self.Code-1])
        print("-"*50)
        found=False
        for row in self.data:
            if row[0]==self.Code:
                found=True
                print("Available Seats : ",row[4])
                seats_to_book = int(input("\nEnter Number of Seats to be booked (age > 5):  "))
                if seats_to_book <= row[4]:
                    row[4] -= seats_to_book
                    self.seats_to_book = seats_to_book
                    self.selected_row = row     
                else:
                    print("No Available seats")
                    return
        if not found:
             print("invalid code")
             return
        print("\nPassenger Details")
        for i in range(self.seats_to_book):
             Name=str(input("Name: "))
             while True:
                try:
                    Age = int(input("Age: "))
                    if Age < 5:
                        raise lessAgeError("Tickets cannot be booked for passengers age less than 5!")
                    break
                except lessAgeError as e:
                    print(e)
             gender=str(input("Gender: "))                       
        while True:
            try:
                 phno=int(input("\nphone number: "))
                 phoneNo=len(str(abs(phno)))
                 if phoneNo>10 or phoneNo<10:
                    raise PhError("Enter valid Phone Number")
                 break
            except PhError as e:
                 print(e)
        email=input("Email: ")              
    def payment(self):
        Bill= self.seats_to_book *self.selected_row[2]
        Tax=Bill*0.1
        Total_Bill=Bill+Tax
        print("\nPayment Details:") 
        while True:   
             try:
               card_no=int(input("Card number: "))
               noDigits=len(str(abs(card_no)))
               if noDigits>12 or noDigits<12:
                 raise NoOfDigitsError("Enter valid Card Number!..")
               break
             except NoOfDigitsError as e:
                 print(e)
        Expiry_Date=input("Expiry Date of the Card(MM/YY): ")
        while True:
             try:
              CVV=int(input("CVV: "))
              NoDigits=len(str(abs(CVV)))
              if NoDigits>3 or NoDigits<3:
                 raise invalidCVV("Enter valid CVV!...")  
              break      
             except invalidCVV as e:
                 print(e)
        print("\n"+"="*80)
        print(" "*30+" BOOKING CONFIRMED")
        print("="*80)
        print("From :  Hyderabad")
        print("To   :  Chennai")
        print("Date :  22/8/2025")
        print("Bus  :  "+self.data[self.Code-1][3])
        print("Time :  9:30AM")
        print("-"*80)
        print(f"Bus Fare   : {Bill}")
        print(f"Tax 10%    : {Tax}")
        print(f"Total Bill : {Total_Bill}")
        print("="*80)
        print(" "*20+"....Tickets Booked Sucessfully....")
        print("="*80)
Bus=AvailableBuses()
Bus.SelectBus()
Bus.payment()