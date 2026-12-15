clear()
good_pumpkins = 0
while True:
    for _ in range(get_world_size()):
        for _ in range(get_world_size()):

            if get_ground_type() != Grounds.Soil:
                till()
            if can_harvest():
                good_pumpkins += 1

            if get_water() < 0.8:
                use_item(Items.Water)
            if get_entity_type() == Entities.Dead_Pumpkin or get_entity_type() == None:

                plant(Entities.Pumpkin)
            move(North)
        move(East)
    if good_pumpkins == get_world_size() ** 2:
        harvest()
    good_pumpkins = 0

