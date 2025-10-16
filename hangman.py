import random
import  hangmanStages
import time

category = int(input(''' 
Enter Category digit from following:
    Category 1: Countries
    Category 2: Planets
    Category 3: Fruits
    '''))

if category == 1:
    words = ['India', 'France', 'Germany', 'Canada', 'Australia']
elif category == 2:
    words = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter']
elif category == 3:
    words = ['Apple', 'Banana', 'Orange', 'Grapes', 'Mango']
else:
    print("Invalid category. Please choose 1, 2, or 3.")
    exit()

chosen_word=random.choice(words).lower()
# print(chosen_word)
display=['_']*len(chosen_word)
print(display)
print("Your 20sec begin now")

lives=6
gameOn=True

start_time=time.time()
print(f"{start_time:.2f}")

while(gameOn):

    elapsed_time=time.time()-start_time
    print(f"{time.time():.2f}")

    if(elapsed_time>30):
        print("Time limit exceded")
        print("The word was: ",chosen_word)
        break

    guess_letter=input("Guess Letter: ").lower()

    if guess_letter in chosen_word:
        for i in range(len(chosen_word)):
            if(chosen_word[i]==guess_letter):
                display[i]=guess_letter
    else:    
        lives-=1

    print(display)

    if(lives==0):
        gameOn=False
        print("You Lose")
        print("The word was: ",chosen_word)
        break
    
    if('_' not in display):
        print("You guessed correct")
        print("The word was: ",chosen_word)
        break
    
    print(hangmanStages.stages[lives])







# import tkinter as tk

# # Create window
# root = tk.Tk()
# root.title("My First Tkinter App")

# # Create a label
# label = tk.Label(root, text="Hello, Tkinter!", font=("Arial", 16))
# label.pack(pady=10)

# # Create a button
# def say_hi():
#     label.config(text="You clicked the button!")

# button = tk.Button(root, text="Click Me", command=say_hi)
# button.pack(pady=5)

# # Run the app
# root.mainloop()
