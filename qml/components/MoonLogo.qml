import QtQuick

Item {
    id: root

    width: 120
    height: 120

    property color glowColor: "#A7D8FF"

    Rectangle {
        id: glow

        anchors.centerIn: parent

        width: 92
        height: 92
        radius: width / 2

        color: root.glowColor
        opacity: 0.18

        SequentialAnimation on scale {

            loops: Animation.Infinite

            NumberAnimation {
                from: 1.00
                to: 1.08
                duration: 2600
                easing.type: Easing.InOutQuad
            }

            NumberAnimation {
                from: 1.08
                to: 1.00
                duration: 2600
                easing.type: Easing.InOutQuad
            }
        }

        Behavior on color {
            ColorAnimation {
                duration: 180
            }
        }
    }

    Rectangle {

        anchors.centerIn: parent

        width: 74
        height: 74
        radius: 37

        color: Qt.rgba(1,1,1,0.04)

        border.width: 1
        border.color: Qt.rgba(1,1,1,0.08)
    }

    Image {

        anchors.centerIn: parent

        width: 70
        height: 70

        source: "../../assets/moon/Moon.webp"

        fillMode: Image.PreserveAspectFit
        smooth: true
        mipmap: true
    }
}