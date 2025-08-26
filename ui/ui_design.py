# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'designTbJyuP.ui'
##
## Created by: Qt User Interface Compiler version 5.14.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QMetaObject, QObject, QPoint,
                            QRect, QSize, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor, QFont,
                           QFontDatabase, QIcon, QLinearGradient, QPalette,
                           QPainter, QPixmap, QRadialGradient)
from PySide6.QtWidgets import *


class Ui_MainWindow(object):

    def setupUi(self, MainWindow):
        if MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 680)
        MainWindow.setMinimumSize(QSize(1100, 680))
        font = QFont()
        font.setBold(False)
        font.setWeight(QFont.Weight.Bold)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, -1)
        self.header = QFrame(self.centralwidget)
        self.header.setObjectName(u"header")
        self.header.setMinimumSize(QSize(0, 100))
        self.header.setFrameShape(QFrame.StyledPanel)
        self.header.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.header)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.header)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setFamily(u"Open Sans")
        font1.setPointSize(40)
        font1.setBold(True)
        font1.setWeight(QFont.Weight.Bold)
        self.label.setFont(font1)
        self.label.setStyleSheet(u"color:rgb(39, 125, 112);\n"
                                 "\n"
                                 "")

        self.horizontalLayout_2.addWidget(self.label)

        self.frame_4 = QFrame(self.frame)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.close = QLabel(self.frame_4)
        self.close.setObjectName(u"close")

        self.horizontalLayout_7.addWidget(self.close, 0, Qt.AlignRight)

        self.horizontalLayout_2.addWidget(self.frame_4, 0, Qt.AlignTop)

        self.horizontalLayout.addWidget(self.frame)

        self.verticalLayout.addWidget(self.header, 0, Qt.AlignTop)

        self.contect = QFrame(self.centralwidget)
        self.contect.setObjectName(u"contect")
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(
            self.contect.sizePolicy().hasHeightForWidth())
        self.contect.setSizePolicy(sizePolicy)
        self.contect.setFrameShape(QFrame.StyledPanel)
        self.contect.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.contect)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.left_content = QFrame(self.contect)
        self.left_content.setObjectName(u"left_content")
        self.left_content.setFrameShape(QFrame.StyledPanel)
        self.left_content.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.left_content)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.frame_2 = QFrame(self.left_content)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, -1, -1, -1)
        self.choose = QPushButton(self.frame_2)
        self.choose.setObjectName(u"choose")
        font2 = QFont()
        font2.setFamily(u"Open Sans")
        font2.setBold(True)
        font2.setWeight(QFont.Weight.Bold)
        self.choose.setFont(font2)
        self.choose.setCursor(QCursor(Qt.PointingHandCursor))
        self.choose.setStyleSheet(u"\n"
                                  "background-color:rgb(39, 125, 112);\n"
                                  "\n"
                                  "color: rgb(255, 255, 255);\n"
                                  "border-radius: 5px;\n"
                                  "padding: 10px;")

        self.verticalLayout_4.addWidget(self.choose)

        self.verticalLayout_3.addWidget(self.frame_2, 0,
                                        Qt.AlignLeft | Qt.AlignTop)

        self.table_import = QTableWidget(self.left_content)
        self.table_import.setObjectName(u"table_import")
        sizePolicy1 = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(
            self.table_import.sizePolicy().hasHeightForWidth())
        self.table_import.setSizePolicy(sizePolicy1)
        self.table_import.setStyleSheet(
            u"background-color: rgb(241, 237, 236);\n"
            "border-radius: 8px;")

        self.verticalLayout_3.addWidget(self.table_import)

        self.shape_import = QLabel(self.left_content)
        self.shape_import.setObjectName(u"shape_import")
        self.shape_import.setStyleSheet(u"color: rgb(197, 196, 214);")

        self.verticalLayout_3.addWidget(self.shape_import)

        self.scrollArea_checkbox = QScrollArea(self.left_content)
        self.scrollArea_checkbox.setObjectName(u"scrollArea_checkbox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(
            self.scrollArea_checkbox.sizePolicy().hasHeightForWidth())
        self.scrollArea_checkbox.setSizePolicy(sizePolicy2)
        self.scrollArea_checkbox.setMinimumSize(QSize(0, 100))
        self.scrollArea_checkbox.setStyleSheet(
            u"background-color: rgb(241, 237, 236);\n"
            "border-radius: 8px;")
        self.scrollArea_checkbox.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(
            u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 528, 100))
        self.scrollArea_checkbox.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_3.addWidget(self.scrollArea_checkbox)

        self.optimasi_k = QCheckBox(self.left_content)
        self.optimasi_k.setObjectName(u"optimasi_k")

        self.verticalLayout_3.addWidget(self.optimasi_k)

        self.frame_nilaiK = QFrame(self.left_content)
        self.frame_nilaiK.setObjectName(u"frame_nilaiK")
        self.frame_nilaiK.setStyleSheet(u"border-radius: 8px;\n"
                                        "background-color: rgb(39, 125, 112);")
        self.frame_nilaiK.setFrameShape(QFrame.StyledPanel)
        self.frame_nilaiK.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_nilaiK)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.Nilai_K = QLabel(self.frame_nilaiK)
        self.Nilai_K.setObjectName(u"Nilai_K")
        self.Nilai_K.setStyleSheet(u"color: rgb(255, 255, 255);")

        self.horizontalLayout_8.addWidget(self.Nilai_K)

        self.spinBox = QSpinBox(self.frame_nilaiK)
        self.spinBox.setObjectName(u"spinBox")
        self.spinBox.setStyleSheet(u"color: rgb(0, 85, 0);\n"
                                   "background-color: rgb(255, 255, 255);\n"
                                   "padding: 10px 10px;\n"
                                   "width : 200px;\n"
                                   "height : 30px;")
        self.spinBox.setMinimum(2)

        self.horizontalLayout_8.addWidget(self.spinBox, 0, Qt.AlignHCenter)

        self.verticalLayout_3.addWidget(self.frame_nilaiK, 0, Qt.AlignLeft)

        self.cluster = QPushButton(self.left_content)
        self.cluster.setObjectName(u"cluster")
        font3 = QFont()
        font3.setFamily(u"Open Sans")
        font3.setPointSize(8)
        font3.setBold(True)
        font3.setWeight(QFont.Weight.Bold)
        self.cluster.setFont(font3)
        self.cluster.setCursor(QCursor(Qt.PointingHandCursor))
        self.cluster.setStyleSheet(u"background-color:rgb(39, 125, 112);\n"
                                   "\n"
                                   "color: rgb(255, 255, 255);\n"
                                   "border-radius: 5px;\n"
                                   "padding: 10px 20px;")

        self.verticalLayout_3.addWidget(self.cluster, 0, Qt.AlignRight)

        self.horizontalLayout_3.addWidget(self.left_content)

        self.scrollArea_2 = QScrollArea(self.contect)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setStyleSheet(
            u"border-color: rgb(255, 255, 255);\n"
            "background-color: rgb(255, 255, 255);")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(
            u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 546, 561))
        self.verticalLayout_5 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.frame_3 = QFrame(self.scrollAreaWidgetContents_3)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMinimumSize(QSize(0, 0))
        self.frame_3.setStyleSheet(u"\n"
                                   "background-color: rgb(255, 255, 255);")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.frame_3.setLineWidth(10)
        self.verticalLayout_6 = QVBoxLayout(self.frame_3)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.frame_8 = QFrame(self.frame_3)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setStyleSheet(u"")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.frame_8.setLineWidth(-26)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.frame_8)
        self.label_2.setObjectName(u"label_2")
        font4 = QFont()
        font4.setFamily(u"Open Sans")
        font4.setPointSize(20)
        font4.setBold(True)
        font4.setWeight(QFont.Weight.Bold)
        self.label_2.setFont(font4)
        self.label_2.setStyleSheet(u"\n"
                                   "color: rgb(39, 125, 112);\n"
                                   "")

        self.horizontalLayout_6.addWidget(self.label_2)

        self.pushButton_3 = QPushButton(self.frame_8)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setFont(font2)
        self.pushButton_3.setCursor(QCursor(Qt.PointingHandCursor))
        self.pushButton_3.setStyleSheet(
            u"background-color:rgb(39, 125, 112);\n"
            "\n"
            "color: rgb(255, 255, 255);\n"
            "border-radius: 5px;\n"
            "padding: 10px 20px;")

        self.horizontalLayout_6.addWidget(self.pushButton_3, 0,
                                          Qt.AlignRight | Qt.AlignBottom)

        self.verticalLayout_6.addWidget(self.frame_8)

        self.verticalSpacer = QSpacerItem(0, 20, QSizePolicy.Minimum,
                                          QSizePolicy.Minimum)

        self.verticalLayout_6.addItem(self.verticalSpacer)

        self.tabel_result = QTableWidget(self.frame_3)
        self.tabel_result.setObjectName(u"tabel_result")
        self.tabel_result.setMaximumSize(QSize(16777215, 80))
        self.tabel_result.setStyleSheet(
            u"background-color: rgb(241, 237, 236);\n"
            "border-radius: 8px;")

        self.verticalLayout_6.addWidget(self.tabel_result)

        self.shape_result = QLabel(self.frame_3)
        self.shape_result.setObjectName(u"shape_result")

        self.verticalLayout_6.addWidget(self.shape_result)

        self.visualisasi = QTabWidget(self.frame_3)
        self.visualisasi.setObjectName(u"visualisasi")
        font5 = QFont()
        font5.setFamily(u"Open Sans")
        font5.setPointSize(8)
        self.visualisasi.setFont(font5)
        self.visualisasi.setCursor(QCursor(Qt.PointingHandCursor))
        self.visualisasi.setFocusPolicy(Qt.NoFocus)
        self.visualisasi.setStyleSheet(
            u"background-color: rgb(39, 125, 112);\n"
            "color: rgb(255, 255, 255);\n"
            "")
        self.visualisasi.setTabPosition(QTabWidget.North)
        self.visualisasi.setTabShape(QTabWidget.Triangular)
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.horizontalLayout_5 = QHBoxLayout(self.tab_2)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.t_sne = QFrame(self.tab_2)
        self.t_sne.setObjectName(u"t_sne")
        self.t_sne.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
                                 "border-radius: 8px;")
        self.t_sne.setFrameShape(QFrame.StyledPanel)
        self.t_sne.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_5.addWidget(self.t_sne)

        self.visualisasi.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.horizontalLayout_4 = QHBoxLayout(self.tab_3)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.distribusi_k = QWidget(self.tab_3)
        self.distribusi_k.setObjectName(u"distribusi_k")
        self.distribusi_k.setStyleSheet(
            u"background-color: rgb(255, 255, 255);\n"
            "border-radius: 8px;")

        self.horizontalLayout_4.addWidget(self.distribusi_k)

        self.visualisasi.addTab(self.tab_3, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.verticalLayout_7 = QVBoxLayout(self.tab_5)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.comboBox = QComboBox(self.tab_5)
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setStyleSheet(u"background-color: rgb(248, 248, 248);\n"
                                    "width: 150px;\n"
                                    "height: 40px;\n"
                                    "color: rgb(0, 0, 0);")

        self.verticalLayout_7.addWidget(self.comboBox, 0, Qt.AlignLeft)

        self.distribution = QFrame(self.tab_5)
        self.distribution.setObjectName(u"distribution")
        self.distribution.setStyleSheet(
            u"background-color: rgb(255, 255, 255);\n"
            "border-radius: 8px;")
        self.distribution.setFrameShape(QFrame.StyledPanel)
        self.distribution.setFrameShadow(QFrame.Raised)

        self.verticalLayout_7.addWidget(self.distribution)

        self.visualisasi.addTab(self.tab_5, "")
        self.tab_6 = QWidget()
        self.tab_6.setObjectName(u"tab_6")
        self.horizontalLayout_9 = QHBoxLayout(self.tab_6)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.groupby = QFrame(self.tab_6)
        self.groupby.setObjectName(u"groupby")
        self.groupby.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
                                   "border-radius: 8px;\n"
                                   "")
        self.groupby.setFrameShape(QFrame.StyledPanel)
        self.groupby.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_9.addWidget(self.groupby)

        self.visualisasi.addTab(self.tab_6, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.horizontalLayout_10 = QHBoxLayout(self.tab_4)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.optimak_k = QFrame(self.tab_4)
        self.optimak_k.setObjectName(u"optimak_k")
        self.optimak_k.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
                                     "border-radius: 8px;")
        self.optimak_k.setFrameShape(QFrame.StyledPanel)
        self.optimak_k.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_10.addWidget(self.optimak_k)

        self.visualisasi.addTab(self.tab_4, "")

        self.verticalLayout_6.addWidget(self.visualisasi)

        self.verticalLayout_5.addWidget(self.frame_3)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_3)

        self.horizontalLayout_3.addWidget(self.scrollArea_2)

        self.right_content = QFrame(self.contect)
        self.right_content.setObjectName(u"right_content")
        self.right_content.setFrameShape(QFrame.StyledPanel)
        self.right_content.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.right_content)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)

        self.horizontalLayout_3.addWidget(self.right_content)

        self.verticalLayout.addWidget(self.contect)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.visualisasi.setCurrentIndex(0)

        QMetaObject.connectSlotsByName(MainWindow)

    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(
            QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(
            QCoreApplication.translate("MainWindow", u"K-Means Clustering",
                                       None))
        self.close.setText("")
        self.choose.setText(
            QCoreApplication.translate("MainWindow", u"Choose File", None))
        self.shape_import.setText("")
        self.optimasi_k.setText(
            QCoreApplication.translate("MainWindow", u"Optimasi K", None))
        self.Nilai_K.setText(
            QCoreApplication.translate("MainWindow", u"Nilai k", None))
        self.cluster.setText(
            QCoreApplication.translate("MainWindow", u"Cluster", None))
        self.label_2.setText(
            QCoreApplication.translate("MainWindow", u"Result", None))
        self.pushButton_3.setText(
            QCoreApplication.translate("MainWindow", u"Downloads", None))
        self.shape_result.setText("")
        self.visualisasi.setTabText(
            self.visualisasi.indexOf(self.tab_2),
            QCoreApplication.translate("MainWindow", u"PCA Analysis", None))
        self.visualisasi.setTabText(
            self.visualisasi.indexOf(self.tab_3),
            QCoreApplication.translate("MainWindow", u" K Distribution", None))
        self.visualisasi.setTabText(
            self.visualisasi.indexOf(self.tab_5),
            QCoreApplication.translate("MainWindow", u"Cluster Distributions",
                                       None))
        self.visualisasi.setTabText(
            self.visualisasi.indexOf(self.tab_6),
            QCoreApplication.translate("MainWindow", u"Cluster Groups", None))
        self.visualisasi.setTabText(
            self.visualisasi.indexOf(self.tab_4),
            QCoreApplication.translate("MainWindow", u" K Optimization", None))

    # retranslateUi
