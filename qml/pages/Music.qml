import QtQuick

Item {
    anchors.fill: parent

    Column {
        anchors.centerIn: parent
        spacing: 12

        Text {
            text: "Music Sync"
            color: "#EAF3FF"
            font.pixelSize: 42
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Text {
            text: "Beat detection coming soon."
            color: "#7F8DA3"
            font.pixelSize: 16
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Rectangle {
            width: 320
            height: 8
            radius: 4
            color: "#131C28"

            Rectangle {
                width: 140
                height: parent.height
                radius: 4
                color: "#A7D8FF"
            }
        }
    }
}