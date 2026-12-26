from PySide6.QtWidgets import QMainWindow
from ui.frmMain import Ui_MainWindow

# 各フォームのインポート
from pc_new_reg import PcNewRegForm
from pc_master import PcMasterForm
from user_master import UserMasterForm
from user_master_edit import UserMasterEditForm
from pc_master_edit import PcMasterEditForm
from pc_info import PcInfoForm
from transfer import TransferForm
from dispose_menu import DisposeMenuForm
from location_report import LocationReportForm
from pc_etc_dispose_report import PcEtcDisposeReportForm
from dispose_label import DisposeLabelForm

class MainMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ボタンイベントの接続
        self.ui.btnNewPcRegister.clicked.connect(self.openPcRegister)
        self.ui.btnPcMasterRegister.clicked.connect(self.openPcMaster)
        self.ui.btnUserMasterRegister.clicked.connect(self.openUserMaster)
        self.ui.btnUserMasterEdit.clicked.connect(self.openUserMasterEdit)
        self.ui.btnPcMasterEdit.clicked.connect(self.openPcMasterEdit)
        self.ui.btnSearchEdit.clicked.connect(self.openPcInfo)
        self.ui.btnTransfer.clicked.connect(self.openTransfer)
        self.ui.btnDispose.clicked.connect(self.openDisposeMenu)
        self.ui.btnLocationReport.clicked.connect(self.openLocationReport)
        self.ui.btnPcEtcDisposeReport.clicked.connect(self.openPcEtcDisposeReport)
        self.ui.btnDisposeLabel.clicked.connect(self.openDisposeLabel)

        self.ui.btnClose.clicked.connect(self.close)

    def openPcRegister(self):
        self.pcRegForm = PcNewRegForm(parent=self)
        self.pcRegForm.show()
        self.hide()

    def openPcMaster(self):
        self.pcMasterForm = PcMasterForm(parent=self)
        self.pcMasterForm.show()
        self.hide()

    def openUserMaster(self):
        self.userMasterForm = UserMasterForm(parent=self)
        self.userMasterForm.show()
        self.hide()

    def openUserMasterEdit(self):
        self.userMasterEditForm = UserMasterEditForm(parent=self)
        self.userMasterEditForm.show()
        self.hide()

    def openPcMasterEdit(self):
        self.pcMasterEditForm = PcMasterEditForm(parent=self)
        self.pcMasterEditForm.show()
        self.hide()

    def openPcInfo(self):
        self.pcInfoForm = PcInfoForm(parent=self)
        self.pcInfoForm.show()
        self.hide()

    def openTransfer(self):
        self.transferForm = TransferForm(parent=self)
        self.transferForm.show()
        self.hide()

    def openDisposeMenu(self):
        self.disposeMenuForm = DisposeMenuForm(parent=self)
        self.disposeMenuForm.show()
        self.hide()

    def openLocationReport(self):
        self.locationReportForm = LocationReportForm(parent=self)
        self.locationReportForm.show()
        self.hide()

    def openPcEtcDisposeReport(self):
        self.pcetcdisposeReportForm = PcEtcDisposeReportForm(parent=self)
        self.pcetcdisposeReportForm.show()
        self.hide()

    def openDisposeLabel(self):
        self.disposeLabelForm = DisposeLabelForm(parent=self)
        self.disposeLabelForm.show()
        self.hide()

if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    window = MainMenu()
    window.show()
    sys.exit(app.exec())
