#!/usr/bin/env python3
"""
Truth or Dare Game
A fun multiplayer game where players choose between answering a truth question
or completing a dare challenge.
"""

import random
import sys


class TruthOrDareGame:
    """Main game class for Truth or Dare"""
    
    def __init__(self):
        self.players = []
        self.current_player_index = 0
        
        # Collection of truth questions
        self.truths = [
            "What is the most embarrassing thing you've ever done?",
            "What is your biggest fear?",
            "Have you ever told a lie to your best friend?",
            "What is your biggest secret?",
            "Who was your first crush?",
            "What is the worst thing you've ever said to someone?",
            "Have you ever cheated on a test?",
            "What is your most embarrassing moment in school?",
            "What is something you've never told anyone?",
            "Who do you have a crush on right now?",
            "What is the meanest thing you've ever done?",
            "Have you ever broken something and blamed someone else?",
            "What is your biggest regret?",
            "What is the last lie you told?",
            "Have you ever stalked someone on social media?",
            "What is your worst habit?",
            "What is the most childish thing you still do?",
            "Have you ever pretended to be sick to skip school or work?",
            "What is the most trouble you've ever been in?",
            "What is something you're glad your parents don't know about?",
        ]
        
        # Collection of dare challenges
        self.dares = [
            "Do 20 pushups right now!",
            "Sing a song chosen by the group.",
            "Dance with no music for 1 minute.",
            "Let another player post anything on your social media.",
            "Eat a spoonful of a condiment of the group's choosing.",
            "Do your best impression of another player.",
            "Speak in an accent for the next 3 rounds.",
            "Let the group give you a new hairstyle.",
            "Post an embarrassing picture of yourself on social media.",
            "Call a random contact and sing them a song.",
            "Do 50 jumping jacks.",
            "Let someone tickle you for 30 seconds.",
            "Wear your clothes backwards for the rest of the game.",
            "Do a cartwheel (or attempt one).",
            "Let another player draw on your face with a marker.",
            "Speak only in rhymes for the next 2 rounds.",
            "Do your best celebrity impression.",
            "Exchange clothes with the player on your right.",
            "Act like your favorite animal until your next turn.",
            "Let the group go through your phone for 2 minutes.",
        ]
    
    def add_players(self):
        """Add players to the game"""
        print("\n" + "="*50)
        print("PLAYER REGISTRATION")
        print("="*50)
        
        while True:
            try:
                num_players = int(input("\nHow many players? (minimum 2): "))
                if num_players < 2:
                    print("You need at least 2 players to play!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number!")
        
        print("\nEnter player names:")
        for i in range(num_players):
            while True:
                name = input(f"Player {i+1}: ").strip()
                if name:
                    self.players.append(name)
                    break
                else:
                    print("Name cannot be empty!")
        
        print(f"\n✓ {len(self.players)} players registered!")
        print(f"Players: {', '.join(self.players)}")
    
    def get_current_player(self):
        """Get the name of the current player"""
        return self.players[self.current_player_index]
    
    def next_player(self):
        """Move to the next player"""
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
    
    def get_random_truth(self):
        """Get a random truth question"""
        return random.choice(self.truths)
    
    def get_random_dare(self):
        """Get a random dare challenge"""
        return random.choice(self.dares)
    
    def play_turn(self):
        """Play a single turn"""
        current_player = self.get_current_player()
        
        print("\n" + "="*50)
        print(f"🎮 {current_player}'s Turn")
        print("="*50)
        
        while True:
            choice = input("\nChoose: [T]ruth or [D]are (or [Q]uit): ").strip().upper()
            
            if choice == 'Q':
                return False
            elif choice == 'T':
                truth = self.get_random_truth()
                print(f"\n❓ TRUTH: {truth}")
                break
            elif choice == 'D':
                dare = self.get_random_dare()
                print(f"\n💪 DARE: {dare}")
                break
            else:
                print("Invalid choice! Please enter T for Truth, D for Dare, or Q to Quit.")
        
        input("\nPress Enter when the challenge is complete...")
        self.next_player()
        return True
    
    def display_welcome(self):
        """Display welcome message"""
        print("\n" + "="*50)
        print("🎉 WELCOME TO TRUTH OR DARE! 🎉")
        print("="*50)
        print("\nHow to play:")
        print("1. Each player takes turns")
        print("2. Choose between Truth or Dare")
        print("3. Answer the truth question or complete the dare")
        print("4. Have fun with your friends!")
        print("\n" + "="*50)
    
    def play(self):
        """Main game loop"""
        self.display_welcome()
        self.add_players()
        
        print("\n" + "="*50)
        print("LET THE GAME BEGIN!")
        print("="*50)
        
        round_number = 1
        while True:
            print(f"\n--- Round {round_number} ---")
            
            if not self.play_turn():
                print("\n" + "="*50)
                print("Thanks for playing Truth or Dare! 👋")
                print("="*50)
                break
            
            round_number += 1


def main():
    """Main entry point"""
    try:
        game = TruthOrDareGame()
        game.play()
    except KeyboardInterrupt:
        print("\n\n" + "="*50)
        print("Game interrupted. Thanks for playing! 👋")
        print("="*50)
        sys.exit(0)


if __name__ == "__main__":
    main()
