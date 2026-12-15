clear()
plant(Entities.Bush)
move(North)
plant(Entities.Bush)
move(North)
plant(Entities.Bush)
move(North)
while True:
	if get_water() <= 0.1:
		use_item(Items.Water)
	if can_harvest():
		harvest()
		plant(Entities.Bush)
		move(North)