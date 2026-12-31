# Mad Libs Program

# The text of each story. The words in curly braces {} are placeholders that get swapped for the player's answers.
storyBodies = [
    "Testing. {bodyPart} {color} {shape} {favoriteArea} {time} {weather}"
]

def questions():
    """
    In this function, we'll be getting the actual words that we will use to madlib the story. 
    They're also variables, but when we make them using the input() function, we can ask the user what they want them to be.
    """
    bodyPart = input("Enter a body part: ")
    color = input("Enter a color: ")
    shape = input("Enter a shape: ")
    favoriteArea = input("Who is your favorite camp area (Don't worry, we're not jealous): ")
    time = input("What time is it in your story? ")
    weather = input("What was the weather ")

    # 'return' hands all of the answers back to whoever called this function.
    return bodyPart, color, shape, favoriteArea, time, weather



def madlibs():
    print("Welcome to Madlibs!\nSelect a story:")
    """
    This is called a list. Lists are made by defining a name for the list (in this case, 'storyTitles'), and using brackets '[]' to open and close them
    Inside these brackets, you can define variables, which can be accessed by using an index, or a number.
    Python indexes from 0, so to access your first variable in the list, we could do: 
    print(storyTitles[0])
    Which would return: "Off to The Waterfront"
    """
    storyTitles = ["Off to The Waterfront", "Trading Post Blues", "Frisbee Fumble"]
    # For loops may seem scary, but this one is just saying "For every 'i'tem in the range of (however many stories are in the list), execute this code"
    for i in range(len(storyTitles)):
        # And this line below, is just printing out the index plus one, a period, and then the title of the story.
        # The i + 1 is just so instead of 0., it will say 1., and so forth.
        print(str(i + 1) + ". " + storyTitles[i])

    # input() always gives us text, so int() turns it into a number. We subtract 1 because the menu starts at 1, but lists start at 0.
    storyChoice = int(input("> ")) - 1
    print("You've selected: ", storyTitles[storyChoice])
    bodyPart, color, shape, favoriteArea, time, weather = questions() # using the questions() function, we are assigning variables, and then..
    print(storyBodies[storyChoice].format(bodyPart=bodyPart, color=color, shape=shape, favoriteArea=favoriteArea, time=time, weather=weather)) # we use them to replace the placeholders in our story bodies!


# Defining a function doesn't run it. This line calls madlibs(), which starts the game!
madlibs()

