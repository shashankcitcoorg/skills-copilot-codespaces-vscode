# Truth or Dare Game 🎉

A fun, interactive Python game that lets you play Truth or Dare with your friends!

## Description

This is a multiplayer Truth or Dare game where players take turns choosing between answering a truth question or completing a dare challenge. The game includes a diverse collection of engaging questions and exciting dares to keep the fun going.

## Features

- ✅ Support for 2 or more players
- ✅ 20+ unique truth questions
- ✅ 20+ unique dare challenges
- ✅ Easy-to-use command-line interface
- ✅ Turn-based gameplay
- ✅ Option to quit anytime

## Requirements

- Python 3.x (Python 3.6 or higher recommended)
- No external dependencies required - uses only Python standard library

## Installation

1. Clone this repository or download the `truth_or_dare.py` file
2. No additional installation required!

## How to Play

### Starting the Game

Run the game using Python:

```bash
python3 truth_or_dare.py
```

Or make it executable and run directly:

```bash
chmod +x truth_or_dare.py
./truth_or_dare.py
```

### Game Flow

1. **Enter Number of Players**: The game will ask how many players are participating (minimum 2)
2. **Enter Player Names**: Each player enters their name
3. **Take Turns**: Players take turns in order
4. **Choose Truth or Dare**: On your turn, press `T` for Truth or `D` for Dare
5. **Complete the Challenge**: Answer the question or complete the dare
6. **Continue Playing**: Press Enter to move to the next player
7. **Quit Anytime**: Press `Q` during your turn to end the game

### Example Game Session

```
==================================================
🎉 WELCOME TO TRUTH OR DARE! 🎉
==================================================

How to play:
1. Each player takes turns
2. Choose between Truth or Dare
3. Answer the truth question or complete the dare
4. Have fun with your friends!

==================================================

How many players? (minimum 2): 3

Enter player names:
Player 1: Alice
Player 2: Bob
Player 3: Charlie

✓ 3 players registered!
Players: Alice, Bob, Charlie

==================================================
🎮 Alice's Turn
==================================================

Choose: [T]ruth or [D]are (or [Q]uit): T

❓ TRUTH: What is your biggest fear?

Press Enter when the challenge is complete...
```

## Game Rules

- **Truth**: When you choose Truth, you must honestly answer the question given to you
- **Dare**: When you choose Dare, you must attempt to complete the challenge
- **Be Respectful**: Keep the game fun and appropriate for all players
- **Have Fun**: The goal is to enjoy time with friends!

## Customization

You can easily customize the game by editing the `truth_or_dare.py` file:

- **Add more truths**: Add questions to the `self.truths` list in the `__init__` method
- **Add more dares**: Add challenges to the `self.dares` list in the `__init__` method
- **Modify game flow**: Edit the methods in the `TruthOrDareGame` class

## Technical Details

The game is implemented as a Python class (`TruthOrDareGame`) with the following key features:

- **Player Management**: Tracks multiple players and rotates turns
- **Random Selection**: Uses Python's `random` module to select questions/dares
- **Input Validation**: Ensures valid player names and choices
- **Graceful Exit**: Handles keyboard interrupts (Ctrl+C) cleanly

## Contributing

Feel free to fork this project and add your own truth questions and dare challenges!

## License

This project is open source and available for anyone to use and modify.

## Have Fun! 🎊

Enjoy playing Truth or Dare with your friends!
