def convert(time):
    hours, minutes = time.split(':')
    hours = int(hours)
    minutes = int(minutes)
    minutes_turned_to_hours = minutes / 60
    return hours + minutes_turned_to_hours
    


def main():
    time = input("Enter a time: ")
    number = convert(time)
    if 7 <= number <= 8:
        print("Breakfast Time")
    elif 12 <= number <= 13:
        print("Lunch Time")
    elif 18 <=  number <= 19:
        print("Dinner Time")
    


if __name__ == "__main__":
    main()

