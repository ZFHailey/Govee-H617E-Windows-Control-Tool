import QtQuick
import QtQuick.Controls

Button {
    id: root

    property color accent: "#A7D8FF"

    implicitWidth: 180
    implicitHeight: 48

    background: Rectangle {

        radius: 12

        color: mouse.containsMouse
               ? Qt.rgba(0.65,0.85,1,0.08)
               : "transparent"

        border.width: mouse.containsMouse ? 1 : 0

        border.color: root.accent

        Behavior on color {
            ColorAnimation { duration: 150 }
        }

        Behavior on border.width {
            NumberAnimation { duration: 150 }
        }
    }

    contentItem: Text {

        text: root.text

        color: mouse.containsMouse
               ? root.accent
               : "#EAF3FF"

        font.pixelSize: 16

        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter

        Behavior on color {
            ColorAnimation { duration: 150 }
        }
    }

    HoverHandler {
        id: mouse
    }
}