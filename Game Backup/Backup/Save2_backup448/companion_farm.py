clear()
companions = set()
for i in range(4):
    for j in range(4):
        till()
        plant(Entities.Carrot)
        plant_type, (x, y) = get_companion()
        companions.add(((x, y), plant_type))
        move(North)
    move(East)
for item in companions:
    print(item)
    if item[1] != None:
        print(item)
        curr_x, curr_y = get_pos_x(), get_pos_y()
        print(curr_x, curr_y)
        x_diff = item[0][0] - curr_x
        y_diff = item[0][1] - curr_y
        print("x diff: ", x_diff, " curr_x: ", curr_x, "dest_x: ", item[0][0])

        if curr_x > 0:
            for _ in range(abs(curr_x)):
                move(West)
        if curr_x < 0:
            for _ in range(abs(curr_x)):
                move(East)
        if curr_y > 0:
            for _ in range(abs(curr_y)):
                move(South)
        if curr_y < 0:
            for _ in range(abs(curr_y)):
                move(North)
        till()
        plant(item[1])
