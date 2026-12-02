from PySide6.QtWidgets import QDialog
from ui.frmDiposeMenu import Ui_Dialog

from dispose_move import DisposeMoveForm
from dispose_history import DisposeHistoryForm

class DisposeMenuForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # 廃棄履歴へ移動
        self.ui.btnDisposeMoveMenu.clicked.connect(self.openDisposeMove)

        # 廃棄履歴管理
        self.ui.btnDisposeHistory.clicked.connect(self.openDisposeHistory)

        # ボタンのデフォルト解除
        self.ui.btnDisposeMoveMenu.setAutoDefault(False)
        self.ui.btnDisposeMoveMenu.setDefault(False)

        self.ui.btnDisposeHistory.setAutoDefault(False)
        self.ui.btnDisposeHistory.setDefault(False)

        self.ui.btnClose.setAutoDefault(False)
        self.ui.btnClose.setDefault(False)

        # ボタンイベント
        self.ui.btnClose.clicked.connect(self.closeWindow)

    def openDisposeMove(self):
        self.disposeMoveForm = DisposeMoveForm(parent=self)
        self.disposeMoveForm.show()
        self.hide()

    def openDisposeHistory(self):
        self.disposeHistoryForm = DisposeHistoryForm(parent=self)
        self.disposeHistoryForm.show()
        self.hide()

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = DisposeMenuForm()
    window.show()

    sys.exit(app.exec())