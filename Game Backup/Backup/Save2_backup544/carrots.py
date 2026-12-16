clear()
while True:
	for _ in range(get_world_size()):
		for _ in range(get_world_size()):
			if get_ground_type() != Grounds.Soil:
				till()
			if get_water() < 0.8:
				use_item(Items.Water)
			if can_harvest():
				harvest()
				plant(Entities.Carrot)
			if get_entity_type() == None:
				plant(Entities.Carrot)
			move(North)
		move(East)