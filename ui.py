# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'calculator.ui'
##
## Created by: Qt User Interface Compiler version 6.6.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PyQt6.QtCore import (QCoreApplication, QMetaObject, QSize)
from PyQt6.QtGui import (QFont)
from PyQt6.QtWidgets import (QApplication, QFormLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(350, 250)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.label_1 = QLabel(self.centralwidget)
        self.label_1.setText(u"첫 번째 숫자:")
        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_1)
        self.numEdit1 = QLineEdit(self.centralwidget)
        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.numEdit1)
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setText(u"두 번째 숫자:")
        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_2)
        self.numEdit2 = QLineEdit(self.centralwidget)
        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.numEdit2)
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setText(u"세 번째 숫자:")
        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)
        self.numEdit3 = QLineEdit(self.centralwidget)
        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.numEdit3)
        self.verticalLayout.addLayout(self.formLayout)
        self.addButton = QPushButton(self.centralwidget)
        self.addButton.setText(u"add")
        self.verticalLayout.addWidget(self.addButton)
        self.resultLabel = QLabel(self.centralwidget)
        self.resultLabel.setText(u"결과: ")
        font = QFont()
        font.setPointSize(14)
        self.resultLabel.setFont(font)
        self.verticalLayout.addWidget(self.resultLabel)
        MainWindow.setCentralWidget(self.centralwidget)
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"세 수 덧셈 계산기", None))

    def retranslateUi(self, MainWindow):
        pass
