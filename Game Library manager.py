#json
import json
def load_game():
    with open('games.json','r') as file:
        games= json.load(file)

    return games

def save_game(games):
    with open('games.json','w') as file:
        json.dump(games,file, indent=4)


    
#This function let user view all the games 
def game_view(games):
    print("=====GAME LIBRARY=====\n")
    count=0
    for game in games:
        count+=1
        print(f'{count}.{game["name"]}')
        print(f'Genre : {game["genre"]}')
        print(f'Rating : {game["rating"]}')
        print()

#This function help added game to current list
def game_add(games):
    name=input("Game:")
    genre=input("Genre:")
    while True:
        try:
          rating=int(input("Rating:"))
        except ValueError:
          print("Invalid rating.Try again.")
          continue
        if 1<= rating <= 10:
          new_game={
               "name":name,
               "genre":genre,
               "rating":rating
               }
          games.append(new_game)
          save_game(games)
          print("Game added successfully")
          break
        else:
            print("Invalid rating.Type again.")

#This function is for user to search for the game they want
def game_search(games):
    search=input("Enter the game name:").lower()
    found=False
    count=0
    for game in games:
        if search in game["name"].lower():
                if not found:
                    print("===Game Found===\n")
                found=True
                count+=1
                print(f'{count}.Name:{game["name"]}')
                print(f'  Genre:{game["genre"]}')
                print(f'  Rating:{game["rating"]}')
                print()
                

    if not found:
        print("===Game Not Found===")

#This feature is for user to update the rating for each game
def game_rating(games):
     search = input("Enter the game name:").lower()
     found=False
     for game in games:
          if search == game["name"].lower():
               found = True
               print("===Game Found===")
               print(f'Name:{game["name"]}')
               print(f'Rating:{game["rating"]}')
               print()

               while True:
                    try:
                         new_rating=int(input("Enter the new rating(1-10):"))
                    except ValueError:
                         print("Please enter a valid number.")
                         continue
                    if 1<= new_rating <= 10:
                         game["rating"] = new_rating
                         save_game(games)
                         print('New rating updated successfully!')
                         print(f'Name:{game["name"]}')
                         print(f'Rating:{game["rating"]}')
                         break
                    else:
                         print("Invalid rating. Try again.")
                         continue

               break
     if not found:
         print("===Game not found===")


#This feature is for user to delete game from their list
def game_delete(games):
    search= input("Enter the game name:").lower()
    found= False
    for game in games:
         if search == game["name"].lower():
              found = True
              print("===Game Found===\n")
              print(f"Name:{game['name']}")
              print(f"Genre:{game['genre']}")
              print(f"Rating:{game['rating']}")
              print()
              confirm=input("Delete this game?(Y/N)").lower()
              if confirm in["y","yes"]:
                   games.remove(game)
                   print("Game deleted successfully!")
                   save_game(games)
              else:
                   print("Game was not deleted.")
              break
    if not found:
         print("===Game not found===")
         

# This feature is to let user know all statistics abt their game list
def show_statistics(games):
     total_num=len(games)
     total_rating=0
     for game in games:
          total_rating+=int(game['rating'])

     average=total_rating/total_num

     for game in games:
          lowest=int(games[0]['rating'])
          if game['rating'] < lowest:
               lowest=game['rating']
     for game in games:
          highest=int(games[0]['rating'])
          if game['rating']>highest:
               highest=game['rating']
     print("===Game Statistics===\n")
     print(f"Total game:{total_num}")
     print(f"Average rating:{average}")
     print(f"Highest rating:{highest}")
     print(f"Lowest rating:{lowest}")
     print()

#Show user the menu list
def show_menu():
     print("===Game Library===\n")
     print("1.View games")
     print("2.Add games")      
     print("3.Search games")
     print("4.Update rating")
     print("5.Delete games")
     print("6.Statistics")
     print("7.Exit")      
     print()   


# Ask  for which feature
def main():
     games=load_game()
     while True:
       show_menu()
       try:
        choice=int(input("Choose an option:"))
       except ValueError:
           print("Please enter a valid number.")
           continue

       if choice == 1:
        game_view(games)
       elif choice == 2:
          game_add(games)
       elif choice ==3:
          game_search(games)
       elif choice ==4:
          game_rating(games)
       elif choice == 5:
          game_delete(games)
       elif choice== 6:
          show_statistics(games)
       elif choice ==7:
          print("Bye!")
          break
       else :
          print("Invalid Option.")

main()

