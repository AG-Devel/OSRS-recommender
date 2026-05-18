import yaml
import requests



class PlayerData():


    def __init__(self,player_name):

        #    import player stats

        self.player_name = player_name
        self.retrieve_player_data()

        with open("../data/level_stats.yaml", 'r') as stream:
            data = yaml.safe_load(stream)


        self.player_hscores = data


    def retrieve_player_data(self):


    

    
        

        player_name_re = self.player_name.replace(' ','+')

        url = f'https://secure.runescape.com/m=hiscore_oldschool/index_lite.json?player={player_name_re}'

        response = requests.get(url)

        data = response.json()

        with open("../data/level_stats.yaml", "w") as file:
            yaml.dump(data, file, default_flow_style=False)
