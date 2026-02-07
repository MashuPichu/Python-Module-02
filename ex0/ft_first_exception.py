# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_first_exception.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: klucchin <klucchin@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/07 10:30:58 by klucchin        #+#    #+#               #
#  Updated: 2026/02/07 12:09:16 by klucchin        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def check_temperatures(temp_str) -> int:
    print("=== Garden Temperature Checker ===\n")

    try:
        temp = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None

    if 0 <= temp <= 40:
        print(f"Temperature {temp} is perfect for plants!")
    elif temp < 0:
        print(f"Error: {temp} is too cold for plants (min 0°C)")
    else:
        print(f"Error: {temp} is too hot for plants (max 40°C)")

    return temp


if __name__ == "__main__":
    temp_str = input("Enter temperature: ")
    check_temperatures(temp_str)
