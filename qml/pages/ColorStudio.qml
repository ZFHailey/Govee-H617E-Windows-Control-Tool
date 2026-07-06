import QtQuick
import "../components"

Item {
    anchors.fill: parent

    property color selectedColor: "#A7D8FF"
    property string hexText: "#A7D8FF"

    Column {
        anchors.fill: parent
        anchors.margins: 18
        spacing: 8

        Text {
            text: "Color Studio"
            color: "#EAF3FF"
            font.pixelSize: 38
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Text {
            text: "Choose a color for your lights"
            color: "#7F8DA3"
            font.pixelSize: 14
            anchors.horizontalCenter: parent.horizontalCenter
        }

        ColorWheel {
            id: wheel
            width: 260
            height: 260
            selectedColor: selectedColor
            anchors.horizontalCenter: parent.horizontalCenter

            onPicked: function(pickedColor) {
                selectedColor = pickedColor
                hexText = pickedColor.toString().toUpperCase()
            }
        }

        Row {
            spacing: 10
            anchors.horizontalCenter: parent.horizontalCenter

            Text {
                text: "Current Color"
                color: "#EAF3FF"
                font.pixelSize: 15
                anchors.verticalCenter: parent.verticalCenter
            }

            Rectangle {
                width: 115
                height: 30
                radius: 9
                color: Qt.rgba(selectedColor.r, selectedColor.g, selectedColor.b, 0.22)
                border.color: selectedColor
                border.width: 1

                Text {
                    anchors.centerIn: parent
                    text: hexText
                    color: "#EAF3FF"
                    font.pixelSize: 13
                }
            }
        }

        Text {
            text: "Favorites"
            color: "#BFE6FF"
            font.pixelSize: 18
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Row {
            spacing: 12
            anchors.horizontalCenter: parent.horizontalCenter

            ColorChip { c: "#A7D8FF" }
            ColorChip { c: "#4F8CFF" }
            ColorChip { c: "#B18CFF" }
            ColorChip { c: "#FFFFFF" }
            ColorChip { c: "#FF7A9A" }
            ColorChip { c: "#66FF99" }
        }

        Rectangle {
            width: 260
            height: 38
            radius: 10
            color: "#101722"
            border.color: selectedColor
            border.width: 1
            anchors.horizontalCenter: parent.horizontalCenter

            TextInput {
                id: hexInput
                anchors.fill: parent
                anchors.leftMargin: 12
                anchors.rightMargin: 12
                verticalAlignment: TextInput.AlignVCenter

                text: hexText
                color: "#EAF3FF"
                selectedTextColor: "#070B12"
                selectionColor: selectedColor
                font.pixelSize: 14

                onAccepted: {
                    selectedColor = text
                    hexText = text.toUpperCase()
                }
            }
        }
    }

    component ColorChip: Rectangle {
        property color c: "#A7D8FF"

        width: 46
        height: 34
        radius: 12
        color: Qt.rgba(c.r, c.g, c.b, 0.18)
        border.color: hover.containsMouse ? c : "transparent"
        border.width: hover.containsMouse ? 2 : 0
        scale: hover.containsMouse ? 1.06 : 1.0

        Behavior on scale {
            NumberAnimation { duration: 120 }
        }

        Rectangle {
            anchors.centerIn: parent
            width: 22
            height: 22
            radius: 11
            color: c
        }

        HoverHandler { id: hover }

        MouseArea {
            anchors.fill: parent
            cursorShape: Qt.PointingHandCursor

            onClicked: {
                selectedColor = c
                hexText = c.toString().toUpperCase()
            }
        }
    }
}