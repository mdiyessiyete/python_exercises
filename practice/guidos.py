expected_bake_time = 40
preparation_time = 0

def bake_time_remaining(elapsed_bake_time):
    return expected_bake_time - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):
    return number_of_layers * 2

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    return (number_of_layers * 2) + elapsed_bake_time

def main():
    print(expected_bake_time)
    print(bake_time_remaining(30))
    print(preparation_time_in_minutes(10))

if __name__ == "__main__":
    main()