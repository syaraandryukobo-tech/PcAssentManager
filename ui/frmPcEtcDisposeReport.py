# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frmPcEtcDisposeReport.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QLabel,
    QPlainTextEdit, QPushButton, QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(520, 460)
        Dialog.setMinimumSize(QSize(520, 460))
        Dialog.setMaximumSize(QSize(520, 460))
        Dialog.setStyleSheet(u"QWidget {\n"
"    background-color: #FFF5F7 ;      /* \u6de1\u3044\u8d64 */\n"
"}")
        self.label_8 = QLabel(Dialog)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setEnabled(False)
        self.label_8.setGeometry(QRect(60, 30, 381, 41))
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
        self.btnClose.setGeometry(QRect(340, 390, 140, 40))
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
        self.lblCreateDate = QLabel(Dialog)
        self.lblCreateDate.setObjectName(u"lblCreateDate")
        self.lblCreateDate.setGeometry(QRect(60, 120, 131, 24))
        self.lblCreateDate.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblCreateDate.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblCreateDate.setFrameShape(QFrame.Shape.NoFrame)
        self.label_13 = QLabel(Dialog)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(40, 90, 61, 26))
        self.label_13.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.btnBrowseFolder = QPushButton(Dialog)
        self.btnBrowseFolder.setObjectName(u"btnBrowseFolder")
        self.btnBrowseFolder.setGeometry(QRect(380, 215, 100, 36))
        font2 = QFont()
        font2.setFamilies([u"Meiryo"])
        font2.setPointSize(14)
        self.btnBrowseFolder.setFont(font2)
        self.btnBrowseFolder.setStyleSheet(u"QPushButton#btnBrowseFolder {\n"
"    background-color: #F2F2F2;\n"
"    color: #000000;\n"
"    border: 1px solid #C8C8C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnBrowseFolder:hover {\n"
"    background-color: #E6E6E6;\n"
"    border: 1px solid #BFBFBF;\n"
"}\n"
"\n"
"QPushButton#btnBrowseFolder:pressed {\n"
"    background-color: #D9D9D9;\n"
"    border: 1px solid #B3B3B3;\n"
"}")
        self.label_14 = QLabel(Dialog)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(40, 150, 61, 26))
        self.label_14.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblSaveFolder = QLabel(Dialog)
        self.lblSaveFolder.setObjectName(u"lblSaveFolder")
        self.lblSaveFolder.setGeometry(QRect(60, 180, 411, 24))
        self.lblSaveFolder.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.lblSaveFolder.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.lblSaveFolder.setFrameShape(QFrame.Shape.NoFrame)
        self.btnExport = QPushButton(Dialog)
        self.btnExport.setObjectName(u"btnExport")
        self.btnExport.setGeometry(QRect(170, 390, 140, 40))
        self.btnExport.setFont(font1)
        self.btnExport.setStyleSheet(u"QPushButton {\n"
"    background-color: #FDECEC; /* \u901a\u5e38\uff1a\u6de1\u3044\u8d64 */\n"
"    color: #000000;\n"
"    border: 1px solid #D9A3A3; /* \u6de1\u3044\u8d64\u306e\u67a0\u7dda */\n"
"    border-radius: 0px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #FADADA; /* \u30db\u30d0\u30fc */\n"
"    color: #000000;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #F2C2C2; /* \u62bc\u4e0b */\n"
"    color: #000000;\n"
"}")
        self.label_15 = QLabel(Dialog)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setGeometry(QRect(40, 265, 71, 26))
        self.label_15.setStyleSheet(u"font-size: 11pt;\n"
"color: #000000;")
        self.txtOtherEquipment = QPlainTextEdit(Dialog)
        self.txtOtherEquipment.setObjectName(u"txtOtherEquipment")
        self.txtOtherEquipment.setGeometry(QRect(120, 270, 331, 101))
        self.txtOtherEquipment.setStyleSheet(u"QPlainTextEdit {\n"
"    border: 1px solid #A0A0A0;   /* \u6a19\u6e96\u3088\u308a\u5c11\u3057\u6fc3\u3044\u30b0\u30ec\u30fc */\n"
"    padding: 2px;\n"
"\u3000font-size: 10pt;\n"
"}\n"
"\n"
"QPlainTextEdit:focus {\n"
"    border: 1px solid #4A90E2;   /* \u6de1\u3044\u9752 */\n"
"    background-color: #FFFFFF;\n"
"}")
        QWidget.setTabOrder(self.btnBrowseFolder, self.txtOtherEquipment)
        QWidget.setTabOrder(self.txtOtherEquipment, self.btnExport)
        QWidget.setTabOrder(self.btnExport, self.btnClose)

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_8.setText(QCoreApplication.translate("Dialog", u"PC\u7b49\u5ec3\u68c4\u30ea\u30b9\u30c8\u51fa\u529b", None))
        self.btnClose.setText(QCoreApplication.translate("Dialog", u"\u9589\u3058\u308b", None))
        self.lblCreateDate.setText("")
        self.label_13.setText(QCoreApplication.translate("Dialog", u"\u4f5c\u6210\u65e5\uff1a", None))
        self.btnBrowseFolder.setText(QCoreApplication.translate("Dialog", u"\u53c2\u7167", None))
        self.label_14.setText(QCoreApplication.translate("Dialog", u"\u4fdd\u5b58\u5148\uff1a", None))
        self.lblSaveFolder.setText("")
        self.btnExport.setText(QCoreApplication.translate("Dialog", u"\u51fa\u529b", None))
        self.label_15.setText(QCoreApplication.translate("Dialog", u"\u305d\u306e\u4ed6\u6a5f\u5668", None))
    # retranslateUi

