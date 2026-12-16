clear()
crops = [Entities.Carrot, Entities.Bush, Entities.Pumpkin, None]
while True:
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            if get_water() < 0.8:
                use_item(Items.Water)
            current_crop = crops[i % len(crops)]
            if can_harvest():
                harvest()
            if current_crop != None:
                if get_ground_type() != Grounds.Soil:
                    till()
                plant(current_crop)

            move(North)
        move(East)
