import QtQuick

Item {
    id: root

    property string text: ""
    property bool selected: false

    signal clicked()

    width: 130
    height: 44

    anchors.horizontalCenter: parent.horizontalCenter

    Rectangle {
        anchors.fill: parent
        radius: 14

        color: selected
               ? Qt.rgba(0.65,0.85,1,0.10)
               : hover.containsMouse
                 ? Qt.rgba(1,1,1,0.03)
                 : "transparent"

        border.width: selected ? 1 : 0
        border.color: "#A7D8FF"

        Behavior on color {
            ColorAnimation { duration: 120 }
        }
    }

    Rectangle {
        width: 3
        radius: 2
        color: "#A7D8FF"

        anchors.left: parent.left
        anchors.leftMargin: 8
        anchors.verticalCenter: parent.verticalCenter

        height: selected ? 22 : 0

        Behavior on height {
            NumberAnimation { duration: 150 }
        }
    }

    Text {
        anchors.centerIn: parent

        text: root.text

        color: selected ? "#DFF2FF" : "#A0AEC0"

        font.pixelSize: 18

        Behavior on color {
            ColorAnimation { duration: 120 }
        }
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