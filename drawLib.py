from svgwrite import Drawing


def drawSquare(
    PDwg: Drawing,
    left: int,
    top: int,
    sideLength: int,
    color: str,
    strokeColor: str,
) -> None:
    PDwg.add(
        PDwg.rect(
            insert=(left, top),
            size=(sideLength, sideLength),
            fill=color,
            stroke=strokeColor,
        )
    )


def drawCircle(
    PDwg: Drawing,
    centerX: int,
    centerY: int,
    radius: int,
    color: str,
    stroke: str,
) -> None:
    PDwg.add(
        PDwg.circle(
            center=(centerX, centerY),
            r=radius,
            fill=color,
            stroke=stroke,
        )
    )


def saveSvg(PDwg: Drawing, Filename: str) -> None:
    PDwg.saveas(Filename, pretty=True, indent=2)