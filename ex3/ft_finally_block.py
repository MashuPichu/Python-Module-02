# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_finally_block.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: klucchin <klucchin@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/07 17:17:03 by klucchin        #+#    #+#               #
#  Updated: 2026/02/09 17:51:38 by klucchin        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def water_plants(plant_list):
    print("Opening watering system")

    try:
        for plant in plant_list:
            plant + ""
            print(f"Watering {plant}")

        print("Closing watering system (cleanup)")
        print("Watering completed successfully!\n")

    except Exception:
        print(f"Error: Cannot water {plant} - invalid plant!")

    finally:
        if plant is None:
            print("Closing watering system (cleanup)\n")
            print("Cleanup always happens, even with errors!")


def test_watering_system():
    print("=== Garden Watering System ===\n")

    good_plants = ["tomato", "lettuce", "carrots"]
    bad_plants = ["tomato", None]

    print("Testing normal watering...")
    water_plants(good_plants)

    print("Testing with error...")
    water_plants(bad_plants)


if __name__ == "__main__":
    test_watering_system()
