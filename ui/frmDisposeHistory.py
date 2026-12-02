# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frmDisposeHistory.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFrame,
    QGroupBox, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QStackedWidget, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(700, 660)
        Dialog.setMinimumSize(QSize(700, 660))
        Dialog.setMaximumSize(QSize(700, 660))
        Dialog.setStyleSheet(u"QWidget {\n"
"    background-color: #FFFDF2 ;      /* \u6de1\u3044\u9ec4\u8272 */\n"
"}")
        self.label_8 = QLabel(Dialog)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setEnabled(False)
        self.label_8.setGeometry(QRect(150, 30, 381, 41))
        font = QFont()
        font.setFamilies([u"Meiryo"])
        font.setPointSize(24)
        font.setBold(True)
        self.label_8.setFont(font)
        self.label_8.setStyleSheet(u"color: #003366;\n"
"font-size: 24pt;\n"
"font-weight: bold;")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.btnClose = QPushButton(Dialog)
        self.btnClose.setObjectName(u"btnClose")
        self.btnClose.setGeometry(QRect(520, 590, 140, 40))
        font1 = QFont()
        font1.setFamilies([u"Meiryo"])
        font1.setPointSize(16)
        self.btnClose.setFont(font1)
        self.btnClose.setStyleSheet(u"QPushButton {\n"
"    background-color: #E0E0E0;      /* \u80cc\u666f\u3088\u308a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    color: #000000;                 /* \u9ed2\u5b57 */\n"
"    border: 1px solid #B8B8B8;      /* \u8584\u3044\u30b0\u30ec\u30fc\u306e\u67a0\u7dda */\n"
"    border-radius: 0px;             /* \u89d2\u4e38\u306a\u3057 */\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #D0D0D0;      /* \u30db\u30d0\u30fc\uff1a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    color: #000000;                 /* \u9ed2\u5b57\u306e\u307e\u307e */\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #C0C0C0;      /* \u62bc\u4e0b\uff1a\u3055\u3089\u306b\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    color: #000000;                 /* \u9ed2\u5b57\u306e\u307e\u307e */\n"
"}\n"
"")
        self.label_7 = QLabel(Dialog)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(50, 90, 61, 26))
        self.label_7.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.cmbProcessType = QComboBox(Dialog)
        self.cmbProcessType.setObjectName(u"cmbProcessType")
        self.cmbProcessType.setGeometry(QRect(120, 90, 150, 26))
        self.cmbProcessType.setStyleSheet(u"QComboBox {\n"
"    border: 1px solid #A0A0A0;   /* \u6a19\u6e96\u3088\u308a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    padding: 2px;\n"
"\u3000font-size: 10pt;\n"
"}\n"
"\n"
"QComboBox:focus {\n"
"    border: 1px solid #4A90E2;   /* \u6de1\u3044\u9752 */\n"
"    background-color: #FFFFFF;\n"
"}")
        self.stkDisposeHistory = QStackedWidget(Dialog)
        self.stkDisposeHistory.setObjectName(u"stkDisposeHistory")
        self.stkDisposeHistory.setGeometry(QRect(30, 130, 641, 441))
        self.pageEraseDate = QWidget()
        self.pageEraseDate.setObjectName(u"pageEraseDate")
        self.gbxDeleteDateSelect = QGroupBox(self.pageEraseDate)
        self.gbxDeleteDateSelect.setObjectName(u"gbxDeleteDateSelect")
        self.gbxDeleteDateSelect.setGeometry(QRect(10, 25, 631, 191))
        font2 = QFont()
        font2.setPointSize(12)
        self.gbxDeleteDateSelect.setFont(font2)
        self.gbxDeleteDateSelect.setStyleSheet(u"QGroupBox {\n"
"    border: none;\n"
"}")
        self.tblEraseDate = QTableWidget(self.gbxDeleteDateSelect)
        if (self.tblEraseDate.columnCount() < 4):
            self.tblEraseDate.setColumnCount(4)
        self.tblEraseDate.setObjectName(u"tblEraseDate")
        self.tblEraseDate.setGeometry(QRect(30, 35, 570, 150))
        self.tblEraseDate.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid #D0D0D0;\n"
"    background-color: white;\n"
"    gridline-color: #E5E5E5;\n"
"}")
        self.tblEraseDate.setColumnCount(4)
        self.gbxDeleteDateInfo = QGroupBox(self.pageEraseDate)
        self.gbxDeleteDateInfo.setObjectName(u"gbxDeleteDateInfo")
        self.gbxDeleteDateInfo.setGeometry(QRect(10, 270, 631, 181))
        self.gbxDeleteDateInfo.setFont(font2)
        self.gbxDeleteDateInfo.setStyleSheet(u"QGroupBox {\n"
"    border: none;\n"
"}")
        self.label_9 = QLabel(self.gbxDeleteDateInfo)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(140, 30, 71, 24))
        self.label_9.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.label_9.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.label_5 = QLabel(self.gbxDeleteDateInfo)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(255, 30, 61, 26))
        self.label_5.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.label_10 = QLabel(self.gbxDeleteDateInfo)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(430, 30, 41, 26))
        self.label_10.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblTerminalName = QLabel(self.gbxDeleteDateInfo)
        self.lblTerminalName.setObjectName(u"lblTerminalName")
        self.lblTerminalName.setGeometry(QRect(315, 30, 111, 24))
        self.lblTerminalName.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblTerminalName.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblManageNo = QLabel(self.gbxDeleteDateInfo)
        self.lblManageNo.setObjectName(u"lblManageNo")
        self.lblManageNo.setGeometry(QRect(215, 30, 31, 24))
        self.lblManageNo.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblManageNo.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblManageNo.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lblUserName = QLabel(self.gbxDeleteDateInfo)
        self.lblUserName.setObjectName(u"lblUserName")
        self.lblUserName.setGeometry(QRect(475, 30, 101, 24))
        self.lblUserName.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblUserName.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblUserName.setFrameShape(QFrame.Shape.NoFrame)
        self.btnEraseRegister = QPushButton(self.gbxDeleteDateInfo)
        self.btnEraseRegister.setObjectName(u"btnEraseRegister")
        self.btnEraseRegister.setGeometry(QRect(460, 130, 140, 40))
        self.btnEraseRegister.setFont(font1)
        self.btnEraseRegister.setStyleSheet(u"QPushButton#btnEraseRegister {\n"
"    background-color: #C6A700;\n"
"    color: white;\n"
"    border: 1px solid #C6A700;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnEraseRegister:hover {\n"
"    background-color: #D9B800;\n"
"    border: 1px solid #D9B800;\n"
"}\n"
"\n"
"QPushButton#btnEraseRegister:pressed {\n"
"    background-color: #A88D00;\n"
"    border: 1px solid #A88D00;\n"
"}\n"
"")
        self.label_11 = QLabel(self.gbxDeleteDateInfo)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(25, 30, 71, 24))
        self.label_11.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.label_11.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblDisposeNo = QLabel(self.gbxDeleteDateInfo)
        self.lblDisposeNo.setObjectName(u"lblDisposeNo")
        self.lblDisposeNo.setGeometry(QRect(100, 30, 31, 24))
        self.lblDisposeNo.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblDisposeNo.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblDisposeNo.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.txtEraseDate = QLineEdit(self.gbxDeleteDateInfo)
        self.txtEraseDate.setObjectName(u"txtEraseDate")
        self.txtEraseDate.setGeometry(QRect(115, 70, 100, 26))
        self.txtEraseDate.setStyleSheet(u"QLineEdit {\n"
"    border: 1px solid #A0A0A0;   /* \u6a19\u6e96\u3088\u308a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    padding: 2px;\n"
"\u3000font-size: 10pt;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #4A90E2;   /* \u6de1\u3044\u9752 */\n"
"    background-color: #FFFFFF;\n"
"}")
        self.label_14 = QLabel(self.gbxDeleteDateInfo)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(25, 70, 81, 26))
        self.label_14.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.stkDisposeHistory.addWidget(self.pageEraseDate)
        self.pageHandOver = QWidget()
        self.pageHandOver.setObjectName(u"pageHandOver")
        self.gbxDeliverySelect = QGroupBox(self.pageHandOver)
        self.gbxDeliverySelect.setObjectName(u"gbxDeliverySelect")
        self.gbxDeliverySelect.setGeometry(QRect(10, 25, 631, 231))
        self.gbxDeliverySelect.setFont(font2)
        self.gbxDeliverySelect.setStyleSheet(u"QGroupBox {\n"
"    border: none;\n"
"}")
        self.tblHandOver = QTableWidget(self.gbxDeliverySelect)
        if (self.tblHandOver.columnCount() < 6):
            self.tblHandOver.setColumnCount(6)
        self.tblHandOver.setObjectName(u"tblHandOver")
        self.tblHandOver.setGeometry(QRect(30, 75, 570, 150))
        self.tblHandOver.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid #D0D0D0;\n"
"    background-color: white;\n"
"    gridline-color: #E5E5E5;\n"
"}")
        self.tblHandOver.setColumnCount(6)
        self.btnSelectAll = QPushButton(self.gbxDeliverySelect)
        self.btnSelectAll.setObjectName(u"btnSelectAll")
        self.btnSelectAll.setGeometry(QRect(30, 30, 100, 36))
        font3 = QFont()
        font3.setFamilies([u"Meiryo"])
        font3.setPointSize(14)
        self.btnSelectAll.setFont(font3)
        self.btnSelectAll.setStyleSheet(u"QPushButton#btnSelectAll {\n"
"    background-color: #F2F2F2;\n"
"    color: #000000;\n"
"    border: 1px solid #C8C8C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnSelectAll:hover {\n"
"    background-color: #E6E6E6;\n"
"    border: 1px solid #BFBFBF;\n"
"}\n"
"\n"
"QPushButton#btnSelectAll:pressed {\n"
"    background-color: #D9D9D9;\n"
"    border: 1px solid #B3B3B3;\n"
"}")
        self.btnClearAll = QPushButton(self.gbxDeliverySelect)
        self.btnClearAll.setObjectName(u"btnClearAll")
        self.btnClearAll.setGeometry(QRect(140, 30, 100, 36))
        self.btnClearAll.setFont(font3)
        self.btnClearAll.setStyleSheet(u"QPushButton#btnClearAll {\n"
"    background-color: #F2F2F2;\n"
"    color: #000000;\n"
"    border: 1px solid #C8C8C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnClearAll:hover {\n"
"    background-color: #E6E6E6;\n"
"    border: 1px solid #BFBFBF;\n"
"}\n"
"\n"
"QPushButton#btnClearAll:pressed {\n"
"    background-color: #D9D9D9;\n"
"    border: 1px solid #B3B3B3;\n"
"}")
        self.gbxDeliveryInfo = QGroupBox(self.pageHandOver)
        self.gbxDeliveryInfo.setObjectName(u"gbxDeliveryInfo")
        self.gbxDeliveryInfo.setGeometry(QRect(10, 270, 631, 181))
        self.gbxDeliveryInfo.setFont(font2)
        self.gbxDeliveryInfo.setStyleSheet(u"QGroupBox {\n"
"    border: none;\n"
"}")
        self.btnHandOverRegister = QPushButton(self.gbxDeliveryInfo)
        self.btnHandOverRegister.setObjectName(u"btnHandOverRegister")
        self.btnHandOverRegister.setGeometry(QRect(460, 130, 140, 40))
        self.btnHandOverRegister.setFont(font1)
        self.btnHandOverRegister.setStyleSheet(u"QPushButton#btnHandOverRegister {\n"
"    background-color: #C6A700;\n"
"    color: white;\n"
"    border: 1px solid #C6A700;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnHandOverRegister:hover {\n"
"    background-color: #D9B800;\n"
"    border: 1px solid #D9B800;\n"
"}\n"
"\n"
"QPushButton#btnHandOverRegister:pressed {\n"
"    background-color: #A88D00;\n"
"    border: 1px solid #A88D00;\n"
"}\n"
"")
        self.txtHandOverDate = QLineEdit(self.gbxDeliveryInfo)
        self.txtHandOverDate.setObjectName(u"txtHandOverDate")
        self.txtHandOverDate.setGeometry(QRect(115, 40, 100, 26))
        self.txtHandOverDate.setStyleSheet(u"QLineEdit {\n"
"    border: 1px solid #A0A0A0;   /* \u6a19\u6e96\u3088\u308a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    padding: 2px;\n"
"\u3000font-size: 10pt;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid #4A90E2;   /* \u6de1\u3044\u9752 */\n"
"    background-color: #FFFFFF;\n"
"}")
        self.label_16 = QLabel(self.gbxDeliveryInfo)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(25, 40, 81, 26))
        self.label_16.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.stkDisposeHistory.addWidget(self.pageHandOver)
        QWidget.setTabOrder(self.btnEraseRegister, self.tblEraseDate)
        QWidget.setTabOrder(self.tblEraseDate, self.txtEraseDate)
        QWidget.setTabOrder(self.txtEraseDate, self.cmbProcessType)
        QWidget.setTabOrder(self.cmbProcessType, self.btnSelectAll)
        QWidget.setTabOrder(self.btnSelectAll, self.btnClearAll)
        QWidget.setTabOrder(self.btnClearAll, self.tblHandOver)
        QWidget.setTabOrder(self.tblHandOver, self.txtHandOverDate)
        QWidget.setTabOrder(self.txtHandOverDate, self.btnHandOverRegister)
        QWidget.setTabOrder(self.btnHandOverRegister, self.btnClose)

        self.retranslateUi(Dialog)

        self.stkDisposeHistory.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_8.setText(QCoreApplication.translate("Dialog", u"\u5ec3\u68c4\u5c65\u6b74\u7ba1\u7406", None))
        self.btnClose.setText(QCoreApplication.translate("Dialog", u"\u9589\u3058\u308b", None))
        self.label_7.setText(QCoreApplication.translate("Dialog", u"\u51e6\u7406\u533a\u5206", None))
        self.gbxDeleteDateSelect.setTitle(QCoreApplication.translate("Dialog", u"\u30c7\u30fc\u30bf\u6d88\u53bb\u3057\u305f\u30d1\u30bd\u30b3\u30f3\u60c5\u5831\u3092\u9078\u629e", None))
        self.gbxDeleteDateInfo.setTitle(QCoreApplication.translate("Dialog", u"\u9078\u629e\u3057\u305f\u30d1\u30bd\u30b3\u30f3\u60c5\u5831\u306e\u5909\u66f4", None))
        self.label_9.setText(QCoreApplication.translate("Dialog", u"\u7ba1\u7406\u756a\u53f7\uff1a", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"\u7aef\u672b\u540d\uff1a", None))
        self.label_10.setText(QCoreApplication.translate("Dialog", u"\u6c0f\u540d\uff1a", None))
        self.lblTerminalName.setText(QCoreApplication.translate("Dialog", u"\u25cb\u25cb\u25cb\u25cb\u25cb\u25cb\u25cb", None))
        self.lblManageNo.setText(QCoreApplication.translate("Dialog", u"\u25cb\u25cb", None))
        self.lblUserName.setText(QCoreApplication.translate("Dialog", u"\u25cb\u25cb\u25cb\u25cb\u25cb\u25cb", None))
        self.btnEraseRegister.setText(QCoreApplication.translate("Dialog", u"\u767b\u9332", None))
        self.label_11.setText(QCoreApplication.translate("Dialog", u"\u5ec3\u68c4\u756a\u53f7\uff1a", None))
        self.lblDisposeNo.setText(QCoreApplication.translate("Dialog", u"\u25cb\u25cb", None))
        self.txtEraseDate.setText("")
        self.label_14.setText(QCoreApplication.translate("Dialog", u"\u30c7\u30fc\u30bf\u6d88\u53bb\u65e5", None))
        self.gbxDeliverySelect.setTitle(QCoreApplication.translate("Dialog", u"\u696d\u8005\u306b\u6e21\u3057\u305f\u30d1\u30bd\u30b3\u30f3\u60c5\u5831\u3092\u9078\u629e", None))
        self.btnSelectAll.setText(QCoreApplication.translate("Dialog", u"\u5168\u9078\u629e", None))
        self.btnClearAll.setText(QCoreApplication.translate("Dialog", u"\u5168\u89e3\u9664", None))
        self.gbxDeliveryInfo.setTitle(QCoreApplication.translate("Dialog", u"\u9078\u629e\u3057\u305f\u30d1\u30bd\u30b3\u30f3\u60c5\u5831\u306e\u5909\u66f4", None))
        self.btnHandOverRegister.setText(QCoreApplication.translate("Dialog", u"\u767b\u9332", None))
        self.txtHandOverDate.setText("")
        self.label_16.setText(QCoreApplication.translate("Dialog", u"\u696d\u8005\u5f15\u6e21\u65e5", None))
    # retranslateUi

