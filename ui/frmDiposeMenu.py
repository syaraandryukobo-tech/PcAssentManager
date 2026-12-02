# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frmDiposeMenu.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QPushButton,
    QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(520, 360)
        Dialog.setMinimumSize(QSize(520, 360))
        Dialog.setMaximumSize(QSize(520, 360))
        Dialog.setStyleSheet(u"QWidget {\n"
"    background-color: #FFFDF2 ;      /* \u6de1\u3044\u9ec4\u8272 */\n"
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
        self.btnDisposeMoveMenu = QPushButton(Dialog)
        self.btnDisposeMoveMenu.setObjectName(u"btnDisposeMoveMenu")
        self.btnDisposeMoveMenu.setGeometry(QRect(100, 110, 300, 36))
        font1 = QFont()
        font1.setFamilies([u"Meiryo"])
        font1.setPointSize(14)
        self.btnDisposeMoveMenu.setFont(font1)
        self.btnDisposeMoveMenu.setStyleSheet(u"QPushButton#btnDisposeMoveMenu {\n"
"    background-color: #F2F2F2;\n"
"    color: #000000;\n"
"    border: 1px solid #C8C8C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnDisposeMoveMenu:hover {\n"
"    background-color: #E6E6E6;\n"
"    border: 1px solid #BFBFBF;\n"
"}\n"
"\n"
"QPushButton#btnDisposeMoveMenu:pressed {\n"
"    background-color: #D9D9D9;\n"
"    border: 1px solid #B3B3B3;\n"
"}")
        self.btnClose = QPushButton(Dialog)
        self.btnClose.setObjectName(u"btnClose")
        self.btnClose.setGeometry(QRect(340, 290, 140, 40))
        font2 = QFont()
        font2.setFamilies([u"Meiryo"])
        font2.setPointSize(16)
        self.btnClose.setFont(font2)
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
        self.btnDisposeHistory = QPushButton(Dialog)
        self.btnDisposeHistory.setObjectName(u"btnDisposeHistory")
        self.btnDisposeHistory.setGeometry(QRect(100, 180, 300, 36))
        self.btnDisposeHistory.setFont(font1)
        self.btnDisposeHistory.setStyleSheet(u"QPushButton#btnDisposeHistory {\n"
"    background-color: #F2F2F2;\n"
"    color: #000000;\n"
"    border: 1px solid #C8C8C8;\n"
"    border-radius: 0px;\n"
"    padding: 4px 12px;\n"
"}\n"
"\n"
"QPushButton#btnDisposeHistory:hover {\n"
"    background-color: #E6E6E6;\n"
"    border: 1px solid #BFBFBF;\n"
"}\n"
"\n"
"QPushButton#btnDisposeHistory:pressed {\n"
"    background-color: #D9D9D9;\n"
"    border: 1px solid #B3B3B3;\n"
"}")
        QWidget.setTabOrder(self.btnDisposeMoveMenu, self.btnDisposeHistory)
        QWidget.setTabOrder(self.btnDisposeHistory, self.btnClose)

        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_8.setText(QCoreApplication.translate("Dialog", u"\u5ec3\u68c4", None))
        self.btnDisposeMoveMenu.setText(QCoreApplication.translate("Dialog", u"\u5ec3\u68c4\u5c65\u6b74\u3078\u79fb\u52d5", None))
        self.btnClose.setText(QCoreApplication.translate("Dialog", u"\u9589\u3058\u308b", None))
        self.btnDisposeHistory.setText(QCoreApplication.translate("Dialog", u"\u5ec3\u68c4\u5c65\u6b74\u7ba1\u7406", None))
    # retranslateUi

