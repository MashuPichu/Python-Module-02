# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_raise_errors.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: klucchin <klucchin@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/09 17:52:08 by klucchin        #+#    #+#               #
#  Updated: 2026/02/09 20:00:10 by klucchin        ###   ########.fr        #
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


def check_plants_health(plant_name, water_level, sunlight_hours):
    check_name(plant_name)
    check_water(water_level)
    check_sunlight(sunlight_hours)


def test_plant_checks():
    print("Testing with good values...")
    check_plants_health("tomato", 5, 5)
    print("Plant 'tomato' is healthy!\n")

    print("Testing empty plant name...")
    try:
        check_plants_health("", 5, 5)
    except ValueError as error:
        print(error)

    print("Testing bad water level...")
    try:
        check_plants_health("tomato", 15, 5)
    except ValueError as error:
        print(error)

    print("Testing bad sunlight hours...")
    try:
        check_plants_health("tomato", 5, 0)
    except ValueError as error:
        print(error)

    print("All error raising tests completed!")


if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===\n")
    test_plant_checks()
