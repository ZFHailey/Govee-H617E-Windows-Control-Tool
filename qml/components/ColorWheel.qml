import QtQuick

Item {
    id: root

    width: 260
    height: 260

    property color selectedColor: "#A7D8FF"
    signal picked(color pickedColor)

    Canvas {
        anchors.fill: parent

        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()

            var cx = width / 2
            var cy = height / 2
            var outer = width / 2 - 8
            var inner = outer - 52

            for (var i = 0; i < 360; i++) {
                ctx.beginPath()
                ctx.lineWidth = outer - inner
                ctx.strokeStyle = Qt.hsla(i / 360, 1.0, 0.5, 1)
                ctx.arc(cx, cy, (outer + inner) / 2, (i - 1) * Math.PI / 180, i * Math.PI / 180)
                ctx.stroke()
            }

            ctx.beginPath()
            ctx.fillStyle = "#070B12"
            ctx.arc(cx, cy, inner - 5, 0, Math.PI * 2)
            ctx.fill()
        }
    }

    Rectangle {
        anchors.centerIn: parent
        width: 172
        height: 172
        radius: 86
        color: root.selectedColor
        opacity: 0.24

        Behavior on color {
            ColorAnimation { duration: 140 }
        }
    }

    Rectangle {
        anchors.centerIn: parent
        width: 150
        height: 150
        radius: 75
        color: "#0B111C"
        border.color: Qt.rgba(0.65, 0.85, 1, 0.12)
        border.width: 1
    }

    Image {
        anchors.centerIn: parent
        width: 145
        height: 145
        source: "../../assets/moon/Moon.webp"
        fillMode: Image.PreserveAspectFit
        smooth: true
        mipmap: true
    }

    Rectangle {
        id: picker
        width: 22
        height: 22
        radius: 11
        color: "white"
        border.width: 3
        border.color: root.selectedColor

        x: root.width / 2 - width / 2
        y: 9

        scale: mouse.pressed ? 1.15 : 1.0

        Behavior on scale {
            NumberAnimation { duration: 120 }
        }
    }

    MouseArea {
        id: mouse
        anchors.fill: parent

        onPressed: updateColor(mouseX, mouseY)
        onPositionChanged: if (pressed) updateColor(mouseX, mouseY)

        function updateColor(mx, my) {
            var cx = root.width / 2
            var cy = root.height / 2
            var dx = mx - cx
            var dy = my - cy
            var angle = Math.atan2(dy, dx)
            var hue = angle / (2 * Math.PI)

            if (hue < 0)
                hue += 1

            var newColor = Qt.hsla(hue, 1, 0.5, 1)
            root.selectedColor = newColor

            var radius = root.width / 2 - 34
            picker.x = cx + Math.cos(angle) * radius - picker.width / 2
            picker.y = cy + Math.sin(angle) * radius - picker.height / 2

            root.picked(newColor)
        }
    }
}