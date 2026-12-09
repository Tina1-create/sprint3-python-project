total_games = len(video_game_sales)
print(total_games)

count = 0
for game in video_game_sales:
    count = count + game[GLOBAL_SALES]
avg_global_sales = count / total_games
print(f"Avg_global_sales: {avg_global_sales}")

top_game_sales = video_game_sales[0][GLOBAL_SALES]
top_game_share = top_game_sales / count * 100
print(f" Top_game_share: {top_game_share}")
