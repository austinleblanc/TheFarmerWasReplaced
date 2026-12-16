from harvest_all import harvest_all
while True:
    clear()
    companions = {}
    for i in range(4):
        for j in range(get_world_size()):
            till()
            plant(Entities.Carrot)
            plant_type, (x, y) = get_companion()
            companions[(x, y)] = plant_type
            move(North)
        move(East)

    for item in companions:
        if companions[item] != None:
            curr_x, curr_y = get_pos_x(), get_pos_y()
            x_diff = item[0] - curr_x
            y_diff = item[1] - curr_y
            if x_diff > 0:
                for _ in range(abs(x_diff)):
                    move(West)
            if x_diff < 0:
                for _ in range(abs(x_diff)):
                    move(East)
            if y_diff > 0:
                for _ in range(abs(y_diff)):
                    move(South)
            if y_diff < 0:
                for _ in range(abs(y_diff)):
                    move(North)
            if get_entity_type() == Entities.Grass:
                till()
                plant(companions[item])
    for _ in range(get_pos_x()):
        move(West)
    for _ in range(get_pos_y()):
        move(South)
    harvest_all()
