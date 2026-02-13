# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_management.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: klucchin <klucchin@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 20:02:06 by klucchin        #+#    #+#               #
#  Updated: 2026/02/13 12:42:29 by klucchin        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def check_name(plant_name):
    if plant_name is None or not plant_name.strip():
        raise ValueError("Error: Plant name cannot be empty!\n")


def check_water(water_value):
    if water_value < 1:
        raise ValueError(
            f"Error: Water level {water_value} is too low (min 1)\n"
        )
    if water_value > 10:
        raise ValueError(
            f"Error: Water level {water_value} is too high (max 10)\n"
        )


def check_sunlight(sun_value):
    if sun_value < 2:
        raise ValueError(
            f"Error: Sunlight hours {sun_value} is too low (min 2)\n"
        )
    if sun_value > 12:
        raise ValueError(
            f"Error: Sunlight value {sun_value} is too high (max 12)\n"
        )

class GardenManager():
    def __init__(self, name):
        self.name = name
    
    def add_plant(plant_list):
        print("Adding plants to garden...")
        for i in range(len(plant_list)):
            try:
                check_name(plant_list[i])
                print(f"Added {plant_list[i].name} successfully")
            except ValueError as e:
                print(e)
    
    def water_plant(plant_list):
        print("Watering plants...")
        print("Opening watering system")
        for i in range(len(plant_list)):
    
    def check_plants_health(plant_name, water_level, sunlight_hours):
        check_name(plant_name)
        check_water(water_level)
        check_sunlight(sunlight_hours)


if __name__ == "__main__":
    plant_list = ["tomato", "lettuce", ""]
    add_plant