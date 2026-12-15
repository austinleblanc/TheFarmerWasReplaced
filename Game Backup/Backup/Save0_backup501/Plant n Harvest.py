#target = Entities.Bush
target = Entities.Grass
#target = Entities.Carrot
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest():
				harvest()
				plant(target)
			else:
				plant(target)
			if get_water() <= 0.1:
				use_item(Items.Water)
			move(North)
		move(East)
	