import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    visible: true
    width: 960
    height: 720
    title: "Moonlight - H617E Control Tool"
    color: "#070B12"

    Rectangle {
        anchors.fill: parent
        color: "#070B12"

        Text {
            text: "☾ Moonlight"
            color: "#EAF3FF"
            font.pixelSize: 48
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 70
        }

        Text {
            text: "H617E CONTROL TOOL"
            color: "#7F8DA3"
            font.pixelSize: 14
            font.letterSpacing: 4
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 135
        }

        Text {
            text: "● Ready"
            color: "#A7D8FF"
            font.pixelSize: 20
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 180
        }

        Rectangle {
            width: 220
            height: parent.height
            color: "#0A0E16"
            border.color: "#182233"

            Text {
                text: "☾"
                color: "#A7D8FF"
                font.pixelSize: 64
                anchors.horizontalCenter: parent.horizontalCenter
                anchors.top: parent.top
                anchors.topMargin: 70
            }

            Column {
                spacing: 24
                anchors.left: parent.left
                anchors.leftMargin: 28
                anchors.top: parent.top
                anchors.topMargin: 210

                Text { text: "⌂  Home"; color: "#A7D8FF"; font.pixelSize: 22 }
                Text { text: "◌  Colors"; color: "#8C9AAF"; font.pixelSize: 22 }
                Text { text: "♫  Music"; color: "#8C9AAF"; font.pixelSize: 22 }
            }

            Text {
                text: "⚙  Settings"
                color: "#8C9AAF"
                font.pixelSize: 22
                anchors.left: parent.left
                anchors.leftMargin: 28
                anchors.bottom: parent.bottom
                anchors.bottomMargin: 60
            }
        }

        Column {
            spacing: 28
            anchors.left: parent.left
            anchors.leftMargin: 280
            anchors.right: parent.right
            anchors.rightMargin: 60
            anchors.top: parent.top
            anchors.topMargin: 260

            SectionBlock {
                title: "Illumination"
                content: "💡  Turn On                         ☾  Turn Off\n\nBrightness    100%\n━━━━━━━━━━━━━━━━━━━━━━●"
            }

            SectionBlock {
                title: "Colors & Scenes"
                content: "Ambient          RGB          Flash          Drop"
            }

            SectionBlock {
                title: "Music Sync"
                content: "♫ Start                         ■ Stop\n\nAudio Level     ▁▂▃▄▅▆▇█▇▆▄▃▂▁"
            }
        }

        Text {
            text: "Moonlight v0.2.0-alpha"
            color: "#657287"
            font.pixelSize: 15
            anchors.left: parent.left
            anchors.leftMargin: 30
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 24
        }

        Text {
            text: "@ZFHailey"
            color: "#A7D8FF"
            font.pixelSize: 16
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 24
        }
    }

    component SectionBlock: Rectangle {
        property string title: ""
        property string content: ""

        width: parent.width
        height: 130
        radius: 18
        color: "#101722"
        border.color: "#1E2B40"

        Text {
            text: "✦ " + parent.title
            color: "#BFE6FF"
            font.pixelSize: 24
            anchors.left: parent.left
            anchors.leftMargin: 28
            anchors.top: parent.top
            anchors.topMargin: 22
        }

        Text {
            text: parent.content
            color: "#EAF3FF"
            font.pixelSize: 18
            lineHeight: 1.25
            anchors.left: parent.left
            anchors.leftMargin: 34
            anchors.right: parent.right
            anchors.rightMargin: 34
            anchors.top: parent.top
            anchors.topMargin: 66
        }
    }
}