import math
import random
import useful_module as um
import tkinter as tk
root = tk.Tk()
root.title("Catan Map Maker (Extended)")
canvas = tk.Canvas(root, width=1000, height=700, bg="CadetBlue3")
width = 1000
height = 700
canvas.pack()
root.resizable(False, False)
tiles = {
    "1" : {"id":"1", "resource":"", "number":"", "neighbors":[2,4,5]},
    "2" : {"id":"2", "resource":"", "number":"", "neighbors":[1,5,6,3]},
    "3": {"id": "3", "resource": "", "number":"", "neighbors": [2,6,7]},
    "4": {"id": "4", "resource": "", "number":"", "neighbors": [1,5,9,8]},
    "5": {"id": "5", "resource": "", "number":"", "neighbors": [1,2,6,10,9,4]},
    "6": {"id": "6", "resource": "", "number":"", "neighbors": [2,3,5,7,10,11]},
    "7": {"id": "7", "resource": "", "number":"", "neighbors": [3,6,11,12]},
    "8": {"id": "8", "resource": "", "number":"", "neighbors": [4,9,14,13]},
    "9": {"id": "9", "resource": "", "number":"", "neighbors": [4,5,8,10,14,15]},
    "10": {"id": "10", "resource": "", "number":"", "neighbors": [5,6,9,15,16,11]},
    "11": {"id": "11", "resource": "", "number":"", "neighbors": [6,7,10,12,16,17]},
    "12": {"id": "12", "resource": "", "number":"", "neighbors": [7,11,17,18]},
    "13": {"id": "13", "resource": "", "number":"", "neighbors": [8,14,19]},
    "14": {"id": "14", "resource": "", "number":"", "neighbors": [8,9,13,15,19,20]},
    "15": {"id": "15", "resource": "", "number":"", "neighbors": [9,10,14,16,20,21]},
    "16": {"id": "16", "resource": "", "number":"", "neighbors": [10,11,15,17,21,22]},
    "17": {"id": "17", "resource": "", "number":"", "neighbors": [11,12,16,18,22,23]},
    "18": {"id": "18", "resource": "", "number":"", "neighbors": [12,17,23]},
    "19": {"id": "19", "resource": "", "number":"", "neighbors": [13,14,20,24]},
    "20": {"id": "20", "resource": "", "number":"", "neighbors": [14,15,19,21,24,25]},
    "21": {"id": "21", "resource": "", "number":"", "neighbors": [15,16,20,22,25,26]},
    "22": {"id": "22", "resource": "", "number":"", "neighbors": [16,17,21,23,26,27]},
    "23": {"id": "23", "resource": "", "number":"", "neighbors": [17,18,22,27]},
    "24": {"id": "24", "resource": "", "number":"", "neighbors": [19,20,25,28]},
    "25": {"id": "25", "resource": "", "number":"", "neighbors": [20,21,24,26,28,29]},
    "26": {"id": "26", "resource": "", "number":"", "neighbors": [21,22,25,27,29,30]},
    "27": {"id": "27", "resource": "", "number":"", "neighbors": [22,23,26,30]},
    "28": {"id": "28", "resource": "", "number":"", "neighbors": [24,25,29]},
    "29": {"id": "29", "resource": "", "number":"", "neighbors": [25,26,30]},
    "30": {"id": "30", "resource": "", "number":"", "neighbors": [29,26,27]},
}
resource_colors = {
    "brick": "firebrick4",
    "wood": "forest green",
    "ore": "gray",
    "wheat": "gold",
    "sheep": "light green",
    "desert": "tan"
}

def red_number_detect():#if two 6s or 8s are next to each other, return True
    global tiles
    output = False
    for tile in tiles:
        if (tiles[tile]["number"] == 8 or tiles[tile]["number"] == 6):
            for neighbor in tiles[tile]["neighbors"]:
                if (tiles[str(neighbor)]["number"] == 8 or tiles[str(neighbor)]["number"] == 6):
                    output = True
                    return output
    return output

def low_number_dist():#if there is more than one 12 or 2 on the same resource, return true
    output = False
    wood_low = 0
    wheat_low = 0
    sheep_low = 0
    brick_low = 0
    ore_low = 0
    for tile in tiles:
        if (tiles[tile]["number"] == 2 or tiles[tile]["number"] == 12):
            if tiles[tile]["resource"] == "wood":
                wood_low += 1
            if tiles[tile]["resource"] == "wheat":
                wheat_low += 1
            if tiles[tile]["resource"] == "sheep":
                sheep_low += 1
            if tiles[tile]["resource"] == "brick":
                brick_low += 1
            if tiles[tile]["resource"] == "ore":
                ore_low += 1
    if wood_low >= 2 or wheat_low >= 2 or sheep_low >= 2 or (brick_low >= 2) or (ore_low >= 2):
        output = True
        return output
    return output

def red_number_dist():#if 6s or 8s count is not between 1 and 2, return true
    global tiles
    output = False
    wood_red = 0
    wheat_red = 0
    sheep_red = 0
    brick_red = 0
    ore_red = 0
    for tile in tiles:
        if (tiles[tile]["number"] == 8 or tiles[tile]["number"] == 6):
            if tiles[tile]["resource"] == "wood":
                wood_red += 1
            if tiles[tile]["resource"] == "wheat":
                wheat_red += 1
            if tiles[tile]["resource"] == "sheep":
                sheep_red += 1
            if tiles[tile]["resource"] == "brick":
                brick_red += 1
            if tiles[tile]["resource"] == "ore":
                ore_red += 1
    if not (um.within(wood_red,1,2) and um.within(wheat_red,1,2) and um.within(sheep_red,1,2)
        and um.within(brick_red,1,2) and um.within(ore_red,1,2)):
        output = True
        return output
    return output

def resource_glob_detect():#if three or more tiles of the same resource type border each other, return true
    global tiles
    output = False
    for tile in tiles:
        for neighbor in tiles[tile]["neighbors"]:
            if tiles[tile]["resource"] == tiles[str(neighbor)]["resource"]:
                for neighbor2 in tiles[str(neighbor)]["neighbors"]:
                    if (tiles[str(neighbor)]["resource"] == tiles[str(neighbor2)]["resource"]) and (str(neighbor2) != tile) and (str(neighbor2) != str(neighbor)):
                        output = True
                        return output
    return output

def map_maker():
    global canvas, resource_colors, tiles
    rejects = 0
    while True:
        resources = ["wood", "wood", "wood", "wood", "wood", "wood",
                     "sheep", "sheep", "sheep", "sheep", "sheep", "sheep",
                     "wheat", "wheat", "wheat", "wheat", "wheat", "wheat",
                     "brick", "brick", "brick", "brick", "brick",
                     "ore", "ore", "ore", "ore", "ore",
                     "desert", "desert"]
        numbers = [2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 8, 8, 8, 9, 9, 9, 10, 10, 10, 11, 11, 11, 12, 12]
        for tile in tiles:
            randy = random.choice(resources)
            tiles[tile]["resource"] = randy
            resources.remove(randy)
            if randy == "desert":
                tiles[tile]["number"] = "0"
            else:
                randy = random.choice(numbers)
                tiles[tile]["number"] = randy
                numbers.remove(randy)
        if red_number_detect() or red_number_dist() or resource_glob_detect() or low_number_dist():
            rejects += 1
            continue
        else:
            print(rejects)
            break

def draw_hex(centerx, centery, radius, color):
    points = []
    for angle in range(-90, 270, 60):
        x = centerx + radius * math.cos(math.radians(angle))
        y = centery + radius * math.sin(math.radians(angle))
        points.extend([x, y])
    canvas.create_polygon(
        points,
        fill=color,
        outline="black",
        width=2,
        joinstyle=tk.MITER
    )

def resource_color(x):
    global resource_colors
    if x  == "wood":
        return resource_colors["wood"]
    elif x == "wheat":
        return resource_colors["wheat"]
    elif x == "sheep":
        return resource_colors["sheep"]
    elif x == "brick":
        return resource_colors["brick"]
    elif x == "ore":
        return resource_colors["ore"]
    elif x == "desert":
        return resource_colors["desert"]
    return None

def map_display():
    map_maker()
    radius = 50 #the lenth from center of hex to point
    spacing = math.sqrt(3) * radius#length of center from hex to side
    side = 2*radius/math.sqrt(3)
    x_center = width/2
    y_center = height/2
    centerx = {
        "1" : x_center - spacing,
        "2" : x_center,
        "3" : x_center + spacing,
        "4" : x_center - (3*spacing/2),
        "5" : x_center - spacing/2,
        "6" : x_center + spacing/2,
        "7" : x_center + (3*spacing/2),
        "8" : x_center - 2*spacing,
        "9" : x_center - spacing,
        "10": x_center,
        "11": x_center + spacing,
        "12": x_center + 2*spacing,
        "13": x_center - (5*spacing/2),
        "14": x_center - (3*spacing/2),
        "15": x_center - spacing/2,
        "16": x_center + spacing/2,
        "17": x_center + (3*spacing/2),
        "18": x_center + (5*spacing/2),
        "19": x_center - 2*spacing,
        "20": x_center - spacing,
        "21": x_center,
        "22": x_center + spacing,
        "23": x_center + 2*spacing,
        "24": x_center - (3*spacing/2),
        "25": x_center - spacing/2,
        "26": x_center + spacing/2,
        "27": x_center + (3*spacing/2),
        "28": x_center - spacing,
        "29": x_center,
        "30": x_center + spacing
    }
    centery = {
        "1" : y_center - 3*(radius + side/2),
        "2" : y_center - 3*(radius + side/2),
        "3" : y_center - 3*(radius + side/2),
        "4" : y_center - 2*(radius + side/2),
        "5" : y_center - 2*(radius + side/2),
        "6" : y_center - 2*(radius + side/2),
        "7" : y_center - 2*(radius + side/2),
        "8" : y_center - (radius + side/2),
        "9" : y_center - (radius + side/2),
        "10": y_center - (radius + side/2),
        "11": y_center - (radius + side/2),
        "12": y_center - (radius + side/2),
        "13": y_center,
        "14": y_center,
        "15": y_center,
        "16": y_center,
        "17": y_center,
        "18": y_center,
        "19": y_center + (radius + side/2),
        "20": y_center + (radius + side/2),
        "21": y_center + (radius + side/2),
        "22": y_center + (radius + side/2),
        "23": y_center + (radius + side/2),
        "24": y_center + 2*(radius + side/2),
        "25": y_center + 2*(radius + side/2),
        "26": y_center + 2*(radius + side/2),
        "27": y_center + 2*(radius + side/2),
        "28": y_center + 3*(radius + side/2),
        "29": y_center + 3*(radius + side/2),
        "30": y_center + 3*(radius + side/2)
    }

    for tile in tiles:
        draw_hex(centerx[tile], centery[tile], radius, resource_color(tiles[tile]["resource"]))
        canvas.create_text(centerx[tile], centery[tile], text = str(tiles[tile]["resource"] + ", " + str(tiles[tile]["number"])), font = ("Arial", 12), fill="black")

#map_display()
canvas.create_text(width/2,30, text = "Press space to make new map,\nBottom hexs are for 1&6 shore.", font = ("Arial", 16), fill="black")
canvas.create_text(width/2,height-30, text = "Created by Robert Geer", font = ("Arial", 16), fill="black")
root.bind("<space>", lambda event: map_display())
root.bind("<Escape>", lambda event: root.destroy())
root.mainloop()
