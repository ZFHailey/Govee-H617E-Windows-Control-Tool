import QtQuick

Rectangle {
    id: root

    property int currentIndex: 0
    signal pageSelected(int index)

    width: 155
    radius: 22

    color: "#0B111C"
    border.color: "#182233"

    MoonLogo {
        width: 82
        height: 82
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.top: parent.top
        anchors.topMargin: 18
    }

    Column {
        spacing: 12
        anchors.top: parent.top
        anchors.topMargin: 110
        anchors.horizontalCenter: parent.horizontalCenter

        SidebarButton { text: "Home"; selected: root.currentIndex === 0; onClicked: root.pageSelected(0) }
        SidebarButton { text: "Colors"; selected: root.currentIndex === 1; onClicked: root.pageSelected(1) }
        SidebarButton { text: "Music"; selected: root.currentIndex === 2; onClicked: root.pageSelected(2) }
    }

    SidebarButton {
        text: "Settings"
        selected: root.currentIndex === 3
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 24
        onClicked: root.pageSelected(3)
    }
}