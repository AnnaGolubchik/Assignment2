# імпорт модуля для формування випадкових значень і модуля для часу
import time
import random

# авторизація
print("🌟 Вітаємо у грі 'Вгадай число'! 🌟")
print("Готовий до виклику? Тоді для початку представся.")
player_name = input("📝 Введи своє ім’я, гравцю: ")
print(f"Привіт, {player_name}! 😎 Готуйся до гри!")
print("✨" * 10)

print(f"{player_name}, чи знайомий(-а) ти з правилами гри?")

# пояснення правила гри
answer = input("Введи Y (так) або N (ні): ").lower()
if answer == "y":
    print("🚀 Чудово! Починаємо!")
else:
    print("🎯 Мета гри — вгадати число, яке загадав комп’ютер.")
    print("🔢 Воно буде в діапазоні від 1 до 50.")
    print("📉 Після кожної спроби ти отримаєш підказку: 'більше' або 'менше'.")
    print("🎯 Вгадай число за найменшу кількість спроб!")
    print("✨" * 10)


print("🤖 Комп’ютер обирає своє таємне число...")
for i in range(5, 0, -1):
    print(f"⏳ {i}", end=" ")
    time.sleep(1)
print("\n🎲 Число обрано! Починаємо гру!")
print("═" * 100)


# гра
play_again = True
while play_again:
    secret_number = random.randint(1, 50)
    count = 0

    game = True
    while game:
        player_choice = input(f"{player_name}, введи число від 1 до 50: ")
        if player_choice.isdigit():
            player_number = int(player_choice)

            if 1 <= player_number <= 50:
                count += 1
                if player_number < secret_number:
                    print("📈 Моє число більше. Спробуй ще!")
                    print("⋆⋆⋆" * 30)
                elif player_number > secret_number:
                    print("📉 Моє число менше. Спробуй ще!")
                    print("⋆⋆⋆" * 30)
                else:
                    print("🎉 Бінго! Ти вгадав число! 🏆")
                    print("🎊" * 30)
                    print(f"👏 {player_name}, ти вгадав число {secret_number} за {count} спроб!")
                    game = False

                    # Пропозиція зіграти ще раз
                    again = input("🔁 Хочеш зіграти ще раз? (Y/N): ").lower()
                    if again != "y":
                        print("💌 Дякуємо за гру! До нових зустрічей! 🌈")
                        print("═" * 100)
                        play_again = False
            else:
                print("⚠️ Число має бути в межах від 1 до 50. Спробуй ще раз.")
                print("⋆⋆⋆" * 30)
        else:
            print("🚫 Помилка! Вводь лише цілі числа.")
            print("⋆⋆⋆" * 30)
