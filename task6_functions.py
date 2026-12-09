def calculate_total_sales(game):
    return game[NA_SALES] + game[EU_SALES] + game[JP_SALES]
print(calculate_total_sales(video_game_sales[0]))

def filter_by_genre(data, genre='Platform'):
    matches = []
    for game in data:
        if game[GENRE] == genre:
            matches.append(game)
    return matches
platform_games = filter_by_genre(video_game_sales)
print(platform_games)

sports_games = filter_by_genre(video_game_sales, 'Sports')
print(sports_games)

def get_summary(game):
     return f"{game[NAME]} ({game[YEAR]}) - {game[GENRE]} - ${game[GLOBAL_SALES]}M"
for game in video_game_sales:
    print(get_summary(game))
     
