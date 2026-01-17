import random 

# Dictionary untuk visual dadu
dice_art = {
    1: " ( . ) ",
    2: " ( : ) ",
    3: " ( :. ) ",
    4: " ( :: ) ",
    5: " ( :.: ) ",
    6: " ( ::: ) "
}

while True:
    choice = input('Roll the dice? (y/n): ').lower()
    if choice == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        
        print(f'Result: {die1} and {die2}')
        print(f'{dice_art[die1]}  {dice_art[die2]}') # Menampilkan visual dadu
        
    elif choice == 'n':
        print('Thanks for playing! 👋')
        break
    else:
        print('Invalid choice! Please enter "y" or "n".')