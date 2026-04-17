from data_package import (
    remove_duplicates,
    strip_whitespaces,
    calculate_mean,
    find_maximum,
    find_minimum,
)

def main():
    user_input = input("Enter numbers separated by commas: ")

    try:

        raw_list = user_input.split(",")


        stripped = strip_whitespaces(raw_list)
        numbers = [float(x) for x in stripped]

        unique_numbers = remove_duplicates(numbers)

        mean_val = calculate_mean(unique_numbers)
        max_val = find_maximum(unique_numbers)
        min_val = find_minimum(unique_numbers)

        print(f"Cleaned Data: {unique_numbers}")
        print(f"Mean: {mean_val:.2f}")
        print(f"Max: {max_val}")
        print(f"Min: {min_val}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()