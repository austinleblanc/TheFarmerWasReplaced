while True:
	if can_harvest():
		harvest()
	if num_items(Items.Carrot) < num_items(Items.Hay):
		if num_items(Items.Hay) >= 2 and num_items(Items.Wood) >= 2:
			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Carrot)
		elif num_items(Items.Hay) > num_items(Items.Wood):		
			plant(Entities.Bush)
		else:
			till()
			
		if get_water() <=0.1:
			use_item(Items.Water)	
		move(North)