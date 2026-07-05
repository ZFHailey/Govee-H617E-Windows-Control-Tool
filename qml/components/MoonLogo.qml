import QtQuick

Item {
    id: root

    width: 120
    height: 120

    property color glowColor: "#A7D8FF"

    Rectangle {
        id: glow

        anchors.centerIn: parent

        width: 110
        height: 110

        radius: width / 2

        color: glowColor
        opacity: 0.12

        scale: pulse.scale

        SequentialAnimation on scale {

            id: pulse

            loops: Animation.Infinite

            NumberAnimation {
                from: 1.0
                to: 1.03
                duration: 4000
                easing.type: Easing.InOutSine
            }

            NumberAnimation {
                from: 1.03
                to: 1.0
                duration: 4000
                easing.type: Easing.InOutSine
            }
        }
    }

    Image {

        anchors.centerIn: parent

        width: 96
        height: 96

        source: "../../assets/moon.png"

        fillMode: Image.PreserveAspectFit
        smooth: true
    }
}