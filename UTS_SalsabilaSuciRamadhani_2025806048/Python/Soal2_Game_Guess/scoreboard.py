import json
from colorama import Fore

FILE_NAME = "scores.json"

def save_score(nama, skor):
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = []

    data.append({"nama": nama, "skor": skor})

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def show_top_scores():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
        
        print(Fore.CYAN + "\n=== LEADERBOARD ===")
        # Mengurutkan skor dari yang tertinggi
        sorted_data = sorted(data, key=lambda x: x['skor'], reverse=True)
        for i, player in enumerate(sorted_data[:5], 1): # Tampilkan top 5
            print(f"{i}. {player['nama']} - {player['skor']} Poin")
    except FileNotFoundError:
        print(Fore.RED + "Belum ada data skor.")