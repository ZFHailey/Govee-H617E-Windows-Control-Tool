import QtQuick

Item {
    anchors.fill: parent

    Column {
        anchors.centerIn: parent
        spacing: 20

        Text {
            text: "Settings"
            color: "#EAF3FF"
            font.pixelSize: 42
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Rectangle {
            width: 420
            height: 70
            radius: 18
            color: "#101722"
            border.color: "#202D42"

            Row {
                anchors.fill: parent
                anchors.margins: 18
                spacing: 16

                Text {
                    anchors.verticalCenter: parent.verticalCenter
                    text: "Auto Connect"
                    color: "#EAF3FF"
                    font.pixelSize: 18
                }

                Item { width: 1; height: 1 }

                Rectangle {
                    anchors.verticalCenter: parent.verticalCenter

                    width: 54
                    height: 30
                    radius: 15

                    color: "#A7D8FF"

                    Rectangle {
                        width: 24
                        height: 24
                        radius: 12
                        x: 27
                        y: 3
                        color: "white"
                    }
                }
            }
        }

        Text {
            text: "More settings coming soon."
            color: "#7F8DA3"
            font.pixelSize: 15
        }
    }
}