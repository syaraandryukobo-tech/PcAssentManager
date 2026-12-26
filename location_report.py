from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox
from ui.frmLocationReport import Ui_Dialog
from PySide6.QtCore import Qt
from datetime import datetime
from pathlib import Path
from openpyxl.styles import Font, PatternFill
import openpyxl
import os

class LocationReportForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.loadInitialDate()

        # ボタンのデフォルト解除
        self.ui.btnExport.setAutoDefault(False)
        self.ui.btnExport.setDefault(False)

        self.ui.btnClose.setAutoDefault(False)
        self.ui.btnClose.setDefault(False)

        # 参照ボタン
        self.ui.btnBrowseFolder.clicked.connect(self.selectFolder)

        # 出力ボタン
        self.ui.btnExport.clicked.connect(self.exportReport)

        # 閉じるボタン
        self.ui.btnClose.clicked.connect(self.closeWindow)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            event.ignore()
            return
        super().keyPressEvent(event)

    def loadInitialDate(self):
        # 初期表示
        self.showCurrentDate()
        self.showdefaultFolder()

    def showCurrentDate(self):
        # 作成日表示
        current_date = datetime.now().strftime("%Y/%m/%d")
        self.ui.lblCreateDate.setText(current_date)

    def showdefaultFolder(self):
        # 保存先初期表示
        self.save_folder = str(Path.home() / "Documents")
        self.ui.lblSaveFolder.setText(self.save_folder)

    def selectFolder(self):
        # 保存先フォルダ選択
        folder = QFileDialog.getExistingDirectory(self, "保存先フォルダ選択", self.save_folder)

        if folder:
            self.save_folder = folder
            self.ui.lblSaveFolder.setText(folder)

    def exportReport(self):
        # 拠点・部別リスト出力
        # ファイル名作成
        current_date = datetime.now().strftime("%Y%m%d")
        file_name = f"拠点・部別リスト_{current_date}.xlsx"

        # フルパス作成
        file_path = os.path.join(self.save_folder, file_name)

        # Workbook作成
        wb = openpyxl.Workbook()

        # 1枚目
        ws = wb.active
        ws.title = "東京本社"

        # 2～4枚目
        wb.create_sheet("大阪支社")
        wb.create_sheet("名古屋支社")
        wb.create_sheet("営業部")

        headers = [
            "管理番号",
            "端末名",
            "ユーザーコード",
            "氏名",
            "所属",
            "メールアドレス",
            "メーカー",
            "機種",
            "型番",
            "形態",
            "シリアル番号",
            "使用開始日",
            "備考"
        ]

        for ws in wb.worksheets:
            for col, header in enumerate(headers, start=1):
                cell = ws.cell(row=1, column=col)
                cell.value =header
                cell.font = Font(bold=True)
                header_fill = PatternFill(fill_type="solid", fgColor="EDEDED")
                cell.fill = header_fill

        source_wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        source_ws = source_wb["パソコン発番表"]

        print(source_ws.max_row)

        for row in range(2, source_ws.max_row + 1):

            department = source_ws.cell(row=row, column=6).value
            location = source_ws.cell(row=row, column=7).value

            if department == "営業部":
                target_ws =wb["営業部"]

            elif location == "東京本社":
                target_ws =wb["東京本社"]

            elif location == "大阪支社":
                target_ws =wb["大阪支社"]

            elif location == "名古屋支社":
                target_ws =wb["名古屋支社"]

            else:
                continue

            target_row = target_ws.max_row + 1

            target_ws.cell(row=target_row, column=1).value = source_ws.cell(row=row, column=1).value
            target_ws.cell(row=target_row, column=2).value = source_ws.cell(row=row, column=2).value
            target_ws.cell(row=target_row, column=3).value = source_ws.cell(row=row, column=3).value
            target_ws.cell(row=target_row, column=4).value = source_ws.cell(row=row, column=5).value
            target_ws.cell(row=target_row, column=5).value = source_ws.cell(row=row, column=6).value
            target_ws.cell(row=target_row, column=6).value = source_ws.cell(row=row, column=4).value
            target_ws.cell(row=target_row, column=7).value = source_ws.cell(row=row, column=9).value
            target_ws.cell(row=target_row, column=8).value = source_ws.cell(row=row, column=10).value
            target_ws.cell(row=target_row, column=9).value = source_ws.cell(row=row, column=11).value
            target_ws.cell(row=target_row, column=10).value = source_ws.cell(row=row, column=12).value
            target_ws.cell(row=target_row, column=11).value = source_ws.cell(row=row, column=13).value
            target_ws.cell(row=target_row, column=12).value = source_ws.cell(row=row, column=14).value
            target_ws.cell(row=target_row, column=12).number_format = "yyyy/m/d"          
            target_ws.cell(row=target_row, column=13).value = source_ws.cell(row=row, column=15).value 

        for ws in wb.worksheets:
            ws.freeze_panes = "A2"
            ws.column_dimensions["A"].width = 10   # 管理番号
            ws.column_dimensions["B"].width = 17   # 端末名
            ws.column_dimensions["C"].width = 15   # ユーザーコード
            ws.column_dimensions["D"].width = 12   # 氏名
            ws.column_dimensions["E"].width = 12   # 所属
            ws.column_dimensions["F"].width = 21   # メールアドレス
            ws.column_dimensions["G"].width = 12   # メーカー
            ws.column_dimensions["H"].width = 13   # 機種
            ws.column_dimensions["I"].width = 12   # 型番
            ws.column_dimensions["J"].width = 12   # 形態
            ws.column_dimensions["K"].width = 15  # シリアル番号
            ws.column_dimensions["L"].width = 12   # 使用開始日
            ws.column_dimensions["M"].width = 20   # 備考

        # 保存
        wb.save(file_path)

        QMessageBox.information(self, "成功", f"拠点・部別リストを出力しました。\n" f"保存先：\n" f"{self.save_folder}")

        print(file_path)

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = LocationReportForm()
    window.show()

    sys.exit(app.exec())