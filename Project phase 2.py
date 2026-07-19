def play(choice):
    global user_score, computer_score

    computer = random.choice(list(choices.keys()))

    user_choice.config(text=f"{choices[choice]}\n{choice}")
    computer_choice.config(text=f"{choices[computer]}\n{computer}")

    if choice == computer:
        result.config(text="🤝 It's a Draw!", fg="orange")

    elif (
        (choice == "Rock" and computer == "Scissors") or
        (choice == "Paper" and computer == "Rock") or
        (choice == "Scissors" and computer == "Paper")
    ):
        user_score += 1
        result.config(text="🎉 You Win!", fg="green")

    else:
        computer_score += 1
        result.config(text="💻 Computer Wins!", fg="red")

    score.config(
        text=f"👩 You: {user_score}     💻 Computer: {computer_score}"
    )


def reset():
    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_choice.config(text="❔")
    computer_choice.config(text="❔")

    result.config(text="Choose an option!", fg=PINK)

    score.config(text="👩 You: 0     💻 Computer: 0")


def exit_game():
    if messagebox.askyesno("Exit", "Do you want to quit?"):
        root.destroy()


def hover_on(event):
    event.widget["bg"] = "#FF85C2"


def hover_off(event):
    event.widget["bg"] = PINK