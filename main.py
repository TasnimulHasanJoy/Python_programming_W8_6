
from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Save svg")
    print("0 - Exit")


def main() -> None:
    print("Program starting.")
    Dwg = Drawing(size=("500px", "300px"))

    while True:
        showOptions()
        Choice = input("Your choice: ")

        if Choice == "1":
            print("Insert square")
            Left = int(input("- Left edge position: "))
            Top = int(input("- Top edge position: "))
            SideLength = int(input("- Side length: "))
            Color = input("- Fill color: ")
            StrokeColor = input("- Stroke color: ")

            drawSquare(Dwg, Left, Top, SideLength, Color, StrokeColor)
            print()

        elif Choice == "2":
            print("Insert circle")
            CenterX = int(input("- Center X coord: "))
            CenterY = int(input("- Center Y coord: "))
            Radius = int(input("- Radius: "))
            Color = input("- Fill color: ")
            StrokeColor = input("- Stroke color: ")

            drawCircle(Dwg, CenterX, CenterY, Radius, Color, StrokeColor)
            print()

        elif Choice == "3":
            Filename = input("Insert filename: ")
            print(f'Saving file to "{Filename}"')
            Confirmation = input("Proceed (y/n)?: ")

            if Confirmation.lower() == "y":
                saveSvg(Dwg, Filename)
                print("Vector saved successfully!")
            else:
                print("Saving cancelled.")

            print()

        elif Choice == "0":
            print("Exiting program.")
            print()
            break

        else:
            print("Unknown option.")
            print()

    print("Program ending.")


if __name__ == "__main__":
    main()