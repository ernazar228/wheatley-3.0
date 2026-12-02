from ai import ask_wheatley
from voice import listen, speak

print("WHEATLEY 3.0 ONLINE")
print("Нажми Enter, чтобы поговорить.")
print("Напиши exit для выхода.\n")

while True:

    command = input("Enter — говорить | exit — выход: ")

    if command.lower() == "exit":
        break

    try:
        message = input("Ты: ")

        if not message:
            print("Уитли ничего не услышал.")
            continue

        answer, elapsed = ask_wheatley(message)

        print("\nWheatley:", answer)
        print(f"Время Gemini: {elapsed:.2f} сек")

        speak(answer)

    except Exception as error:
        print("Ошибка:", error)