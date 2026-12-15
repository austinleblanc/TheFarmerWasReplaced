clear()
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):

			if (i % 2 == 0 and j % 2 == 0) or (i % 2 == 1 and j % 2 == 1):
				if get_water() < 0.8:
					use_item(Items.Water)
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Tree)
			else:
				harvest()
			move(North)
		move(East)