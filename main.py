import random
class PickANumberGame():
  def __init__(self):
    self.chances = 7
    self.guesses = 0
    self.number = random.randint(1, 10)

  @staticmethod
  def welcome():
    print("Welcome, please pick a number from 1 - 10 or press ENTER to quit")

  def goodbye(self):
    print("Goodbye, thank you for playing!")
    return
  
  def game(self):
    while self.guesses < self.chances:
      userInput = input("Pick a number: ")

      if userInput == "":
        self.goodbye()
        return
        
      try:
        guess = int(userInput)
      except ValueError:
        print("Please enter a valid integer...")
        continue
  
      self.guesses += 1
  
      if guess == self.number:
        print(f"You win, you guessed the numer: ({self.number}) in {self.guesses} guesses!")
        break
  
      if self.guesses >= self.chances and guess != self.number:
        print(f"You lose, the number was {self.number}")
        break
      elif guess < self.number:
        print("Too low")
      elif guess > self.number:
        print("Too high")
    
  def restart(self):
    while True:
      choice = input("Press R to restart the game or ENTER to quit: ")
      if choice.lower() == "r":
        print("Restarting the game...\n")
        self.chances = 7
        self.guesses = 0
        self.number = random.randint(1, 10)
  
  
        self.game()
      else:
        self.goodbye()
        return
    
def main():
  play = PickANumberGame()
  play.welcome()
  play.game()
  play.restart()

if __name__=="__main__":
  main()