import time
import os
import sys

os.system("")  # включает ANSI-цвета в Windows

GOLD   = "\033[93m"
CYAN   = "\033[96m"
GREEN  = "\033[92m"
WHITE  = "\033[97m"
RESET  = "\033[0m"

print()
print(GOLD + "        А Н Е К Д О Т" + RESET)
print()

# Батарейка (прогресс-бар) в одной строке
total = 30
for i in range(total + 1):
    filled = "█" * i
    empty  = "░" * (total - i)
    percent = int(i / total * 100)
    color = GREEN if percent < 100 else CYAN
    sys.stdout.write(f"\r  {color}[{filled}{empty}]{RESET} {GOLD}{percent:3d}%{RESET}")
    sys.stdout.flush()
    time.sleep(0.03)
print()
print()

# Спокойный анекдот в столбик, по буквам
joke = [
    "Приходит мужик к врачу и говорит:",
    "— Доктор, у меня проблема: я всё время забываю, куда кладу вещи.",
    "Врач спрашивает:",
    "— И давно это у вас?",
    "Мужик:",
    "— Да вот, как выйду из кабинета — сразу и забуду.",
]

for line in joke:
    sys.stdout.write("  " + WHITE)
    for ch in line:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(0.025)
    sys.stdout.write(RESET + "\n")
    sys.stdout.flush()
    time.sleep(0.3)

print()
print(GOLD + "        ★  КОНЕЦ  ★" + RESET)
print()