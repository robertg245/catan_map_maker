import math
import random
import tkinter as tk
#there are five resources: brick, wood, ore, wheat, sheep
#and one desert tile
root = tk.Tk()
root.title("Catan Map Maker (Classic)")
canvas = tk.Canvas(root, width=1000, height=700, bg="CadetBlue3")
width = 1000
height = 700
canvas.pack()
root.resizable(False, False)
resource_colors = {
    "brick": "firebrick4",
    "wood": "forest green",
    "ore": "gray",
    "wheat": "gold",
    "sheep": "light green",
    "desert": "tan"
}

#classic catan has 19 hex tiles, all of whom have at least 3 neighbors, as listed with each index, id is redundant
tiles = {
    "1" : {"id":"1", "resource":"", "number":"", "neighbors":[2,4,5]},
    "2" : {"id":"2", "resource":"", "number":"", "neighbors":[1,5,6,3]},
    "3": {"id": "3", "resource": "", "number":"", "neighbors": [2,6,7]},
    "4": {"id": "4", "resource": "", "number":"", "neighbors": [1,5,9,8]},
    "5": {"id": "5", "resource": "", "number":"", "neighbors": [1,2,6,10,9,4]},
    "6": {"id": "6", "resource": "", "number":"", "neighbors": [2,3,5,7,10,11]},
    "7": {"id": "7", "resource": "", "number":"", "neighbors": [3,6,11,12]},
    "8": {"id": "8", "resource": "", "number":"", "neighbors": [4,9,13]},
    "9": {"id": "9", "resource": "", "number":"", "neighbors": [4,5,10,14,13,8]},
    "10": {"id": "10", "resource": "", "number":"", "neighbors": [5,6,9,11,14,15]},
    "11": {"id": "11", "resource": "", "number":"", "neighbors": [6,7,10,12,15,16]},
    "12": {"id": "12", "resource": "", "number":"", "neighbors": [7,11,16]},
    "13": {"id": "13", "resource": "", "number":"", "neighbors": [8,9,14,17]},
    "14": {"id": "14", "resource": "", "number":"", "neighbors": [9,10,13,15,17,18]},
    "15": {"id": "15", "resource": "", "number":"", "neighbors": [10,11,14,16,18,19]},
    "16": {"id": "16", "resource": "", "number":"", "neighbors": [11,12,15,19]},
    "17": {"id": "17", "resource": "", "number":"", "neighbors": [13,14,18]},
    "18": {"id": "18", "resource": "", "number":"", "neighbors": [17,14,15,19]},
    "19": {"id": "19", "resource": "", "number":"", "neighbors": [18,15,16]},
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

def red_number_dist():#if there is a 6 or 8 on more than one of the same resource type, return true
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
    if wood_red >= 2 or wheat_red >= 2 or sheep_red >= 2 or (brick_red >= 2) or (ore_red >= 2):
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
        resources = ["wood", "wood", "wood", "wood", "wheat", "wheat", "wheat", "wheat", "sheep",
                     "sheep", "sheep", "sheep", "brick", "brick", "brick", "ore", "ore", "ore", "desert"]
        numbers = [2, 3, 3, 4, 4, 5, 5, 6, 6, 8, 8, 9, 9, 10, 10, 11, 11, 12]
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
        if red_number_detect() or red_number_dist() or resource_glob_detect() or low_number_dist():#checks if map is legal, brute force map generation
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

def map_display(): #function for displaying finished map
    map_maker()
    radius = 50
    spacing = math.sqrt(3) * radius
    side = 2*radius/math.sqrt(3)
    centerx = {
        "1" : width/2 - spacing,
        "2" : width / 2,
        "3" : width / 2 + spacing,
        "4" : width / 2 - spacing/2 - spacing,
        "5" : width / 2 - spacing/2,
        "6" : width / 2 - spacing/2 + spacing,
        "7" : width / 2 - spacing/2 + 2*spacing,
        "8" : width/2 - 2*spacing,
        "9" : width/2 - spacing,
        "10": width/2,
        "11": width/2 + spacing,
        "12": width/2 + 2*spacing,
        "13" : width / 2 - spacing/2 - spacing,
        "14" :width / 2 - spacing/2,
        "15" : width / 2 - spacing/2 + spacing,
        "16" : width / 2 - spacing/2 + 2*spacing,
        "17": width/2 - spacing,
        "18": width/2,
        "19": width/2 + spacing
    }
    centery = {
        "1" : height/2 - (2*radius + side),
        "2" : height/2 - (2*radius + side),
        "3" : height/2 - (2*radius + side),
        "4" : height/2 - (radius + side/2),
        "5" : height/2 - (radius + side/2),
        "6" : height/2 - (radius + side/2),
        "7" : height/2 - (radius + side/2),
        "8" : height/2,
        "9" : height/2,
        "10": height/2,
        "11": height/2,
        "12": height/2,
        "13" : height/2 + (radius + side/2),
        "14" : height/2 + (radius + side/2),
        "15" : height/2 + (radius + side/2),
        "16" : height/2 + (radius + side/2),
        "17": height/2 + (2*radius + side),
        "18": height/2 + (2*radius + side),
        "19": height/2 + (2*radius + side)
    }

    for tile in tiles:
        draw_hex(centerx[tile], centery[tile], radius, resource_color(tiles[tile]["resource"]))
        canvas.create_text(centerx[tile], centery[tile], text = str(tiles[tile]["resource"] + ", " + str(tiles[tile]["number"])), font = ("Arial", 12), fill="black")

#map_display()
canvas.create_text(width/2,50, text = "Press space to make new map,\nBottom hexs are for 1&6 shore.", font = ("Arial", 16), fill="black")
canvas.create_text(width/2, 650, text = "Created by Robert Geer", font = ("Arial", 16), fill="black")
root.bind("<space>", lambda event: map_display())
root.bind("<Escape>", lambda event: root.destroy())
root.mainloop()
