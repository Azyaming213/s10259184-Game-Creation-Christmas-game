players = ['Hafu', 'Toast', 'Pokimane', 'Pewdiepie', 'Ninja', 'Markiplier']
results = [[98, 107, 87, 121],
           [88, 111],
           [79, 130, 99],
           [86, 100, 121, 66, 98],
           [108, 79, 92],
           [77, 126, 93, 100, 73, 89]]

print("Player       Games Wins Total")
for i, player in enumerate(players):  #i used ai for this since i was a little confused about this part
    total_points = sum(results[i])
    num_games = len(results[i])
    num_wins = sum(1 for score in results[i] if score >= 100)
    print(f"{player:<10} {num_games:>5} {num_wins:>4} {total_points:>6}")
