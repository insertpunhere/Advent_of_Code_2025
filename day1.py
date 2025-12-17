input_path = r"C:\Users\ejame\OneDrive\Desktop\AoC-2025\inputs\input-day1.txt" 
input = open(input_path)
lines = input.readlines()


#MAKES THE DIRECTIONS LIST
directions = []
index = 0
for i in lines:
    directions.append(i)
    #print(directions[index])
    directions[index] = directions[index][:-1]
    #print(index, directions[index])
    index += 1



# DECLARING VARIABLES FOR MAIN FOR LOOP
zero_count = 0
zero_points = 0
zeros_from_overrotation = 0
over_rotate = False
zeros_from_single_cross = 0
zero_clicks = 0
dial_point = 50
turn_right = 'R'
turn_left = 'L'

#RUNS THROUGH DIRECTIONS, DETERMINES LEFT OR RIGHT, TARGETS NUMBER AND ADD TO MOVENUMBER STRING
index = 0
for i in directions:
    # TURN RIGHT
    if directions[index][0] == turn_right:
        # GRAB THE TURN NUMBER FROM DIRECTIONS[INDEX]
        strindex = 1
        movenumber = ''
        for i in range(len(directions[index])-1):
            movenumber += directions[index][strindex]
            strindex += 1
        movenumber = int(movenumber)

        # IF THE NUMBER OF ROTATIONS IS GREATER THAN ONE, COUNT THE TIMES ZERO IS PASSED AND FIND REMAINDER
        if movenumber > 199:
            over_rotate = True
            rotation_count = movenumber/100

        if movenumber > 99:
            movenumber = movenumber%100

        # MOVE THE DIAL
        if dial_point + movenumber <= 99:
            dial_point += movenumber
        else:
            if dial_point != 0: zeros_from_single_cross += 1 
            dial_point = dial_point+movenumber-100     
        
    # TURN LEFT
    elif directions[index][0] == turn_left:
        # GRAB THE TURN NUMBER FROM DIRECTIONS[INDEX] and make an INT
        strindex = 1
        movenumber = ''
        for i in range(len(directions[index])-1):
            movenumber += directions[index][strindex]
            strindex += 1
        movenumber = int(movenumber)
        # print('DIRECTIONS', directions[index], 'NUMBER:',movenumber, 'INDEX:',index)

        # IF THE NUMBER OF ROTATIONS IS GREATER THAN ONE, COUNT THE TIMES ZERO IS PASSED AND FIND REMAINDER
        if movenumber > 199:
            over_rotate = True
            rotation_count = movenumber/100
            
        if movenumber > 99:
            movenumber = movenumber%100

        # MOVE THE DIAL
        if dial_point - movenumber >= 0:
            dial_point -= movenumber
        else: 
            if dial_point != 0: zeros_from_single_cross += 1 
            dial_point = 100 - (abs(movenumber)-dial_point)

    #COUNT OVERROTATION
    if over_rotate == True:
        if dial_point == 0: zeros_from_overrotation+=int(rotation_count)-1 
        else: zeros_from_overrotation+=int(rotation_count)
    over_rotate = False    

    # INCREASE THE ZERO COUNT AND ZERO CLICKS IF DIAL LAND ON ZERO 
    if dial_point == 0:
        zero_points += 1
        # print('zero points', zero_points, 'dial reads', dial_point)
    index += 1
    zero_clicks = zeros_from_single_cross+zero_points+zeros_from_overrotation
    # print(dial_point, directions[index-1], zero_clicks, index)
print('ZEROS part I:',zero_points, ' ZERO POINTS:', zero_points, ' ZEROS FROM OVERROT:', zeros_from_overrotation, 'ZEROS FROM SING:', zeros_from_single_cross)
print('ZEROS PART II:',zero_clicks)