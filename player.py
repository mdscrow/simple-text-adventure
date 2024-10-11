from items import *
from map import rooms

inventory = [item_id, item_laptop, item_money]

# Start game at the reception
current_room = rooms["Reception"]

#maximum carry weight
max_weight = 2.5

#current carry weight
current_weight = 0