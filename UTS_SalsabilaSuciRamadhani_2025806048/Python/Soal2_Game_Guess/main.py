from colorama import init, Fore
from game import play_game
import scoreboard

# Inisialisasi warna agar otomatis reset
init(autoreset=True)

print(Fore.CYAN + "=== GUESS BATTLE GAME ===")

# Loop untuk 3 pemain bergantian sesuai request tugasmu sebelumnya
for i in range(3):
    print(Fore.BLUE + f"\n--- GILIRAN PLAYER {i+1} ---")
    name = input("Masukkan nama pemain: ")
    total_score = 0

    # Main dari level 1 sampai 3
    for level in range(1, 4):
        score = play_game(level)
        total_score += score
        
        # Opsional: Jika kalah di salah satu level, game over untuk player tersebut
        if score == 0:
            print(Fore.RED + f"Kamu gagal di level {level}!")
            break

    print(Fore.YELLOW + f"\nTotal skor {name}: {total_score}")
    scoreboard.save_score(name, total_score)

# Setelah 3 pemain selesai bermain, tampilkan ranking tertinggi
scoreboard.show_top_scores()