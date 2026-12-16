clear()
crops = [Entities.Carrot, Entities.Bush, Entities.Pumpkin, None]
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if get_water() < 0.8:
				use_item(Items.Water)
			if get_pos_x() == 0:
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Carrot)

			elif i % 2 == 0:

				if can_harvest():
					harvest()
					plant(Entities.Bush)
			else:
				harvest()
			move(North)
		move(East)
		