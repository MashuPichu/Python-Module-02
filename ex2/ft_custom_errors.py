# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_custom_errors.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: klucchin <klucchin@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/07 13:13:05 by klucchin        #+#    #+#               #
#  Updated: 2026/02/07 17:14:27 by klucchin        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class GardenError(Exception):
    def __init__(self, message="A garden error occurred."):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="A plant problem occurred."):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="A watering problem occurred."):
        super().__init__(message)


def check_plant(plant_name):
    if plant_name == "tomato":
        raise PlantError(f"The {plant_name} plant is wilting!")


def check_water(level):
    if level < 5:
        raise WaterError("Not enough water in the tank!")


def test_garden():
    for func in (
        lambda: check_plant("tomato"),
        lambda: check_water(2)
    ):
        try:
            func()
        except GardenError as e:
            print("Caught a garden error:", e)




def main():
    print("=== Custom Garden Errors Demo ===")
    
    try:
        print("Testing PlantError...")
        check_plant("tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    
    try:
        print("Testing WaterError...")
        check_water(2)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    
    print("Testing catching all garden errors...")
    
    test_garden()
    
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()

