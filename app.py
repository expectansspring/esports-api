from flask import Flask
from flask import render_template
from flask import abort
import json

GAME_NAMES = {
    "dota2": "Dota 2",
    "cs2": "Counter-Strike 2"
}

app = Flask(__name__)

def is_valid_game(game):
    return game in GAME_NAMES

def load_json(filename):
    with open(f"data/{filename}", encoding="utf-8") as file:
        return json.load(file)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/<game>")
def game_page(game):

    if not is_valid_game(game):
        abort(404)

    teams = load_json("teams.json")

    result = []

    for team in teams:
        if team["game"] == game:
            result.append(team)

    return render_template(
        "game.html",
        game_name=GAME_NAMES[game],
        teams=result
    )

@app.route("/<game>/team/<int:team_id>")
def team_page(game, team_id):

    if not is_valid_game(game):
        abort(404)

    teams = load_json("teams.json")

    selected_team = {}

    for team in teams:
        if team["game"] == game and team["id"] == team_id:
            selected_team = team
            break

    if not selected_team:
        abort(404)

    players = load_json("players.json")

    team_players = []

    for player in players:
        if player["team_id"] == team_id:
            team_players.append(player)

    return render_template(
        "team.html",
        team=selected_team,
        players=team_players
    )

@app.route("/player/<int:player_id>")
def player_page(player_id):

    players = load_json("players.json")

    for player in players:
        if player["id"] == player_id:
            return render_template(
                "player.html",
                player=player
            )

    abort(404)

@app.route("/api/disciplines")
def get_disciplines():

    data = load_json("disciplines.json")

    return data

@app.route("/api/<game>/teams")
def get_teams(game):

    if not is_valid_game(game):
        return {"error": "Game not found"}, 404

    teams = load_json("teams.json")

    result = []

    for team in teams:
        if team["game"] == game:
            result.append(team)

    return result

@app.route("/api/<game>/teams/<int:team_id>")
def get_team(game, team_id):

    if not is_valid_game(game):
        return {"error": "Game not found"}, 404

    teams = load_json("teams.json")

    for team in teams:
        if team["game"] == game and team["id"] == team_id:
            return team

    return {"error": "Team not found"}, 404


@app.route("/api/<game>/teams/<int:team_id>/players")
def get_players(game, team_id):

    if not is_valid_game(game):
        return {"error": "Game not found"}, 404

    players = load_json("players.json")

    results = []

    for player in players:
        if player["team_id"] == team_id:
            results.append(player)

    return results

@app.route("/api/players/<int:player_id>")
def get_player(player_id):

    players = load_json("players.json")

    for player in players:
        if player["id"] == player_id:
            return player

    return {"error": "Player not found"}, 404

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )