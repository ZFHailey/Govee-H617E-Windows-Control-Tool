import QtQuick

Rectangle {
    id: root

    property alias text: label.text
    property color accent: "#A7D8FF"
    signal clicked()

    width: 135
    height: 42
    radius: 12

    color: hover.containsMouse ? Qt.rgba(accent.r, accent.g, accent.b, 0.10) : "transparent"
    border.width: hover.containsMouse ? 1 : 0
    border.color: accent

    Text {
        id: label
        anchors.centerIn: parent
        color: hover.containsMouse ? accent : "#EAF3FF"
        font.pixelSize: 16
    }

    HoverHandler {
        id: hover
    }

    MouseArea {
        anchors.fill: parent
        cursorShape: Qt.PointingHandCursor
        onClicked: root.clicked()
    }
}