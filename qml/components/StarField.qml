import QtQuick

Item {
    id: root

    anchors.fill: parent

    Repeater {
        model: 22

        Rectangle {

            width: Math.random() * 3 + 1
            height: width

            radius: width / 2

            color: "#A7D8FF"

            opacity: Math.random() * 0.45 + 0.1

            x: Math.random() * root.width
            y: Math.random() * root.height

            SequentialAnimation on opacity {

                loops: Animation.Infinite

                PauseAnimation {
                    duration: Math.random() * 6000
                }

                NumberAnimation {
                    to: 0.75
                    duration: 1800
                    easing.type: Easing.InOutSine
                }

                NumberAnimation {
                    to: 0.12
                    duration: 1800
                    easing.type: Easing.InOutSine
                }
            }
        }
    }
}