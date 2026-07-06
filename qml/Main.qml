import QtQuick
import QtQuick.Controls

import "components"

ApplicationWindow {
    id: app

    visible: true
    width: 1000
    height: 720
    title: "Moonlight - H617E Control Tool"
    color: "#070B12"

    property int currentIndex: 0

    Rectangle {
        anchors.fill: parent
        color: "#070B12"

        StarField {}

        Sidebar {
            id: sidebar
            x: 22
            y: 22
            height: parent.height - 44
            currentIndex: app.currentIndex

            onPageSelected: function(index) {
                app.currentIndex = index

                if (index === 0)
                    pageLoader.source = "pages/Home.qml"
                else if (index === 1)
                    pageLoader.source = "pages/ColorStudio.qml"
                else if (index === 2)
                    pageLoader.source = "pages/Music.qml"
                else if (index === 3)
                    pageLoader.source = "pages/Settings.qml"
            }
        }

        Loader {
            id: pageLoader

            anchors.left: sidebar.right
            anchors.leftMargin: 24
            anchors.right: parent.right
            anchors.rightMargin: 34
            anchors.top: parent.top
            anchors.topMargin: 24
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 24

            source: "pages/Home.qml"
        }
    }
}