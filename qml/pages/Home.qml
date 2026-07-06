import QtQuick
import QtQuick.Controls
import "../components"

Item {
    anchors.fill: parent

    property string statusText: "● Ready"
    property int brightnessValue: 100

    Connections {
        target: bluetooth

        function onStatusChanged(status) {
            statusText = status
        }
    }

    Column {
        anchors.centerIn: parent
        spacing: 16

        MoonLogo {
            width: 120
            height: 120
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Text {
            text: "Moonlight"
            color: "#EAF3FF"
            font.pixelSize: 48
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Text {
            text: "H617E CONTROL TOOL"
            color: "#7F8DA3"
            font.pixelSize: 14
            font.letterSpacing: 4
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Text {
            text: statusText
            color:
                statusText.indexOf("Connected") !== -1 ? "#67FF98" :
                statusText.indexOf("Working") !== -1 ? "#FFD76A" :
                statusText.indexOf("Setting") !== -1 ? "#FFD76A" :
                statusText.indexOf("Failed") !== -1 ? "#FF6A7F" :
                "#A7D8FF"
            font.pixelSize: 19
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Rectangle {
            width: 540
            height: 280
            radius: 22
            color: "#101722"
            border.color: "#202D42"

            Column {
                anchors.fill: parent
                anchors.margins: 24
                spacing: 18

                Row {
                    spacing: 18
                    anchors.horizontalCenter: parent.horizontalCenter

                    GlowButton {
                        text: "Turn On"
                        onClicked: bluetooth.turnOn()
                    }

                    GlowButton {
                        text: "Turn Off"
                        onClicked: bluetooth.turnOff()
                    }
                }

                Text {
                    text: "Brightness    " + brightnessValue + "%"
                    color: "#8EA1BA"
                    font.pixelSize: 16
                }

                Slider {
                    id: brightnessSlider
                    width: parent.width
                    from: 1
                    to: 100
                    value: 100

                    onMoved: {
                        brightnessValue = Math.round(value)
                        brightnessTimer.restart()
                    }
                }

                Timer {
                    id: brightnessTimer
                    interval: 350
                    repeat: false
                    onTriggered: bluetooth.setBrightness(brightnessValue)
                }

                Rectangle {
                    width: parent.width
                    height: 1
                    color: "#202D42"
                }

                InfoRow { label: "Status"; value: statusText }
                InfoRow { label: "Current Scene"; value: "Ambient" }
                InfoRow { label: "Firmware"; value: "H617E" }
            }
        }
    }

    component InfoRow: Row {
        property string label
        property string value

        spacing: 24

        Text {
            width: 150
            text: label
            color: "#8EA1BA"
            font.pixelSize: 16
        }

        Text {
            text: value
            color: "#EAF3FF"
            font.pixelSize: 16
        }
    }
}