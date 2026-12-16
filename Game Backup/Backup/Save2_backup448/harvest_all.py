for _ in range(get_world_size()):
	for _ in range(get_world_size()):
		harvest()
		move(North)
	move(East)