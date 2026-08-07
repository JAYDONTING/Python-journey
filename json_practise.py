import json
games=[{
    "name":"Valorant",
    "genre":"shooting",
    "rating":9
},
{
    "name":"Street Fighter",
    "genre":"action",
    "rating":8
},
{
    "name":"Minecraft",
    "genre":"sandbox",
    "rating":10
}]

with open('games_practise.json','w') as file:
    json.dump(games, file, indent=4)

