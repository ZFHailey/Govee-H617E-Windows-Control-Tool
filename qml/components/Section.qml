import QtQuick
import QtQuick.Controls

Item {
    id: root

    property string title: ""

    default property alias content: contentArea.data

    width: parent ? parent.width : 800
    implicitHeight: contentArea.implicitHeight + 70

    Column {

        anchors.fill: parent
        spacing: 18

        Row {

            spacing: 10

            Text {
                text: "✦"
                color: "#A7D8FF"
                font.pixelSize: 18
            }

            Text {
                text: root.title
                color: "#EAF3FF"
                font.pixelSize: 28
            }
        }

        Rectangle {

            width: parent.width
            height: 1

            color: "#162232"
            opacity: .8
        }

        Column {

            id: contentArea

            spacing: 18
            width: parent.width
        }
    }
}