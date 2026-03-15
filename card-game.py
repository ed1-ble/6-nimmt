from os import system, name
import random

### DEFINES ###
TURNS = 10 # NOTE: Turns = No. of Cards in Hand
CARDS_IN_DECK = 104

### GLOBALS ###
round = 0
players = []
# deck is supposedly global and constant as cards only get reshuffled
deck = [0]*CARDS_IN_DECK

### CLASSES ###

class card():
    def __init__(self,num,catfaces):
        self.num = num
        self.catfaces = catfaces

class player():
    def __init__(self,isComputer,name):
        # Mutables
        self.hand = []
        self.catfaces = 0
        # Constants
        self.isComputer = isComputer
        self.name = name

### CARD OPS ###

def removeFromDeck(local_deck,index):
    # pop an item at specified index
   #updated_deck = [0] * (len(local_deck) - 1)
   # for i in range(len(local_deck)):
    local_deck.pop(index)
    return local_deck

    #return updated_deck 

def initDeck():
    deck = [0]*CARDS_IN_DECK
    for i in range(CARDS_IN_DECK):
        randint = int(random.random()*5)+1
        randint = 7 if randint == 5 else randint
        deck[i] = card(i+1, randint)
    return deck

def drawHand(local_deck):
    hand = [0] * TURNS
    for i in range(TURNS):
        randint = int(random.random()*len(local_deck))
        hand[i] = local_deck[randint]
        local_deck = removeFromDeck(local_deck,randint)
    return hand, local_deck

def shuffleDeck():
    return

### DISPLAY OPS ###

def flush():
    # cls for powershell (school computer)
    # clear for bash linux (my laptop)
    system('cls') if name == 'nt' else system('clear')

### SEARCH OPS ###

def binSearch(array,target):
    head = 0
    tail = len(array) - 1
    mid = (tail-head)//2

### CORE GAME LOGIC ###

def playerTurn():
    return

def computerTurn():
    return

def playRound():
    # Get deck for round by shuffling/init, make a local version
    # please NEVER change global deck
    local_deck = []
    if round == 0:
        global deck
        deck = initDeck()
        local_deck = deck
    else:
        local_deck = shuffleDeck()

    # Draw a hand of 10 cards for each player
    global players
    for i in range(len(players)):
        players[i].hand, local_deck = drawHand(local_deck)
        for j in range(TURNS):
            print(players[i].hand[j])
            print(players[i].hand[j].num)
    print('length of deck:',len(local_deck))

def initGame(num_human_plr, num_ai_plr):
    # init array of player as objects
    global players 
    players = [0]*(num_human_plr+num_ai_plr)

    for i in range(num_human_plr+num_ai_plr):
        if (i >= num_human_plr):
            players[i] = player(True, 'Player'+str(i))
        else:
            players[i] = player(False, 'Player'+str(i))
    playRound()
        
### MAIN ###

def main():
    flush()
    num_human_plr = int(input("Enter num of human players: "))
    num_ai_plr = int(input("Enter num of computer players: "))
    initGame(num_human_plr,num_ai_plr)
    
main()
