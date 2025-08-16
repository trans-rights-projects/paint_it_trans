import json

def generate_trans_flag_square(start_x, start_y, size=5):

    trans_colors = [19, 28, 5, 28, 19]

    coords = []
    colors = []

    for y in range(size):
        color_index = y % len(trans_colors)
        row_color = trans_colors[color_index]

        for x in range(size):
            coords.extend([start_x + x, start_y + y])
            colors.append(row_color)

    return {
        "colors": colors,
        "coords": coords
    }

if __name__ == "__main__":
    try:
        start_x = int(input("Enter top-left X coordinate: "))
        start_y = int(input("Enter top-left Y coordinate: "))
        size = int(input("Square size (default 5): ") or 5)

        flag_data = generate_trans_flag_square(start_x, start_y, size)
      
        with open("trans_square.json", "w") as f:
            json.dump(flag_data, f, indent=2)

        print(f"Successfully created {size}x{size} trans pride flag at ({start_x},{start_y})")

    except ValueError:
        print("Error: Please enter valid integers for coordinates and size")
