import random

word_list = ["python", "hangman", "developer", "keyboard", "programming"]
max_tries = 6

def pick_word():
    return random.choice(word_list)

def show_board(word, found_letters, tries_used):
    blanks = ""
    for ch in word:
        if ch in found_letters:
            blanks += ch + " "
        else:
            blanks += "_ "
    print("\n" + blanks.strip())
    print("Wrong guesses left:", max_tries - tries_used)
    if found_letters:
        print("Letters tried:", ", ".join(sorted(found_letters)))
    else:
        print("Letters tried: (none yet)")

def ask_letter(found_letters):
    while True:
        guess = input("\nPick a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Just one letter please, a-z only.")
            continue

        if guess in found_letters:
            print("Already tried that one, pick another.")
            continue

        return guess

def run_game():
    word = pick_word()
    found_letters = set()
    tries_used = 0

    print("\n--- HANGMAN ---")
    print("Word length:", len(word), "| You get", max_tries, "wrong guesses before you lose.")

    while tries_used < max_tries:
        show_board(word, found_letters, tries_used)

        won = True
        for ch in word:
            if ch not in found_letters:
                won = False
                break
        if won:
            print("\nNice, you got it! The word was:", word)
            return

        guess = ask_letter(found_letters)
        found_letters.add(guess)

        if guess in word:
            print("Nice, '" + guess + "' is in there.")
        else:
            tries_used += 1
            print("Nope, '" + guess + "' isn't in the word.")

        won = True
        for ch in word:
            if ch not in found_letters:
                won = False
                break
        if won:
            show_board(word, found_letters, tries_used)
            print("\nNice, you got it! The word was:", word)
            return

    print("\nOut of guesses! The word was:", word)

def main():
    playing = True
    while playing:
        run_game()
        again = input("\nWant another round? (y/n): ").lower().strip()
        playing = again == "y"

    print("\nCatch you later!")

main()