clear()
for _ in range(get_world_size()):
    for _ in range(get_world_size()):
        till()
        plant(Entities.Sunflower)
        move(North)
    move(East)
while True:
    flower_powers = [7, 8, 9, 10, 11, 12, 13, 14, 15]
    while len(flower_powers) > 0:
        power = flower_powers.pop()
        for _ in range(get_world_size()):
            for _ in range(get_world_size()):
                if measure() == power:
                    harvest()
                move(North)
            move(East)