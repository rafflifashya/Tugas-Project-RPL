import random 

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input('Guess the number between 1 and 100: '))

        # Tambahan: Cek apakah angka di dalam range 1-100
        if guess < 1 or guess > 100:
            print('Out of range! Please pick between 1 and 100.')
            continue

        if guess < number_to_guess:
            print('Too low! 📉')
        elif guess > number_to_guess:
            print('Too high! 📈')
        else:
            print(f'Congratulations! {number_to_guess} is correct! 🎉')
            break
    except ValueError:
        print('Invalid input! Please enter a WHOLE number.')