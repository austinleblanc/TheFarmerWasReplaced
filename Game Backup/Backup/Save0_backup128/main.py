while True:
	if can_harvest():
		harvest()
		if num_items(Items.Carrot) < num_items(Items.Hay):
			till()
			plant(Entities.Carrot)
		elif num_items(Items.Hay) > num_items(Items.Wood):		
			plant(Entities.Bush)
		if get_water() <=0.1:
			use_item(Items.Water)	
		move(North)