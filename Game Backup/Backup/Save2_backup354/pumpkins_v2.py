good_pumpkins = 0
while True:
	for _ in range(get_world_size()):
		for _ in range(get_world_size()):
			if get_ground_type() != Grounds.Soil:
				till()
			if get_water() < 0.8:
				use_item(Items.Water)
			while not (get_entity_type() == Entities.Pumpkin and can_harvest()):
				plant(Entities.Pumpkin)
			move(North)
		move(East)
	harvest()
	good_pumpkins = 0
