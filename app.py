from datetime import datetime
PIN = 1234
Balance = 10000
Transactions = [10000]
while True:
    print("welcome to ATM")
    print("Insert card there")
    inserted=int(input('1- yes,0-no:'))
    if inserted == 1:
        user_PIN = int(input('Enter your PIN:'))
        if user_PIN == PIN:
            print('''
                Avaliable Languges:
                    1. English
                    2. Hindi
                ''')
            languges = int(input("select any one of the languges above:"))
            print('''
                  1. Deposit
                  2. Withdrawal
                  3. Balance class/ mini stetement
                  4. pin check
                  ''')
            option = int(input('selected any one of the option above: '))
            if option == 1:
                amount = int(input('Enter the cash:'))
                if amount % 100 == 1:
                    print('cash has been accepted:')
                    balance += amount
                    transactions.append(amount)
                else:
                    print('Invalid cash/feed only multiples of numbers')
            elif option == 2:
                amount = int(input('Enter the amount:'))
                if amount<balance and amount % 100 == 0:
                    print('collect the cash:')
                    balance += amount
                    transactions.append(-amount)
                else:
                    print('No balance / cash is not avaliable:')
            elif option == 3:
                 datetime = datetime.now()
                 date = datetime.strftime( '%d/%m/%Y ')
                 time = datetime.strftime( '%I:%M.%p ')
                 
                 print(
                     f'''
                          State Bank of India
        Data:{date}                         Time:{time}
        Transaction:
                        '''
                    )
                 for transaction in transactions:
                     print(transaction)
                     print('Balance :',balance)
            elif option == 4:
                         old_pin = int(input('Enter your old pin:'))
                         if old_pin == PIN:
                             new_pin = int(input(''))
                             print('Enter your new pin:')
                             PIN = new_pin
                         else:
                             print('Invalid pin / Try again:')
            else:
                print('you selecetd invalid option:')