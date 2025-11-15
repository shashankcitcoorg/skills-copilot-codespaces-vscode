#!/usr/bin/env python3
"""
Demo script to showcase the Truth or Dare game
This simulates a game session for demonstration purposes
"""

import sys
import time

def print_slowly(text, delay=0.03):
    """Print text with a slight delay for better readability"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def demo_game():
    """Demonstrate the Truth or Dare game"""
    
    print("\n" + "="*60)
    print("TRUTH OR DARE GAME - DEMONSTRATION")
    print("="*60)
    
    print("\nThis demo shows how the game works when playing with friends.")
    print("\n" + "="*60)
    
    # Show game start
    print_slowly("\n🎉 WELCOME TO TRUTH OR DARE! 🎉")
    print("\nHow to play:")
    print("1. Each player takes turns")
    print("2. Choose between Truth or Dare")
    print("3. Answer the truth question or complete the dare")
    print("4. Have fun with your friends!")
    
    # Show player registration
    print("\n" + "="*60)
    print("PLAYER REGISTRATION")
    print("="*60)
    print("\nHow many players? (minimum 2): 3")
    print("\nEnter player names:")
    print("Player 1: Alice")
    print("Player 2: Bob")
    print("Player 3: Charlie")
    print("\n✓ 3 players registered!")
    print("Players: Alice, Bob, Charlie")
    
    # Show Round 1
    print("\n" + "="*60)
    print("LET THE GAME BEGIN!")
    print("="*60)
    print("\n--- Round 1 ---")
    print("\n" + "="*60)
    print("🎮 Alice's Turn")
    print("="*60)
    print("\nChoose: [T]ruth or [D]are (or [Q]uit): T")
    print_slowly("\n❓ TRUTH: What is your biggest fear?")
    print("\n[Alice answers: 'I'm afraid of heights!']")
    print("\nPress Enter when the challenge is complete...")
    time.sleep(1)
    
    # Show Round 2
    print("\n--- Round 2 ---")
    print("\n" + "="*60)
    print("🎮 Bob's Turn")
    print("="*60)
    print("\nChoose: [T]ruth or [D]are (or [Q]uit): D")
    print_slowly("\n💪 DARE: Do 20 pushups right now!")
    print("\n[Bob does 20 pushups]")
    print("\nPress Enter when the challenge is complete...")
    time.sleep(1)
    
    # Show Round 3
    print("\n--- Round 3 ---")
    print("\n" + "="*60)
    print("🎮 Charlie's Turn")
    print("="*60)
    print("\nChoose: [T]ruth or [D]are (or [Q]uit): T")
    print_slowly("\n❓ TRUTH: Who was your first crush?")
    print("\n[Charlie answers the question]")
    print("\nPress Enter when the challenge is complete...")
    time.sleep(1)
    
    # Show game ending
    print("\n--- Round 4 ---")
    print("\n" + "="*60)
    print("🎮 Alice's Turn")
    print("="*60)
    print("\nChoose: [T]ruth or [D]are (or [Q]uit): Q")
    print("\n" + "="*60)
    print("Thanks for playing Truth or Dare! 👋")
    print("="*60)
    
    print("\n" + "="*60)
    print("END OF DEMONSTRATION")
    print("="*60)
    print("\nTo play the actual game, run:")
    print("  python3 truth_or_dare.py")
    print("\nHave fun with your friends! 🎊")
    print("="*60 + "\n")

if __name__ == "__main__":
    demo_game()
