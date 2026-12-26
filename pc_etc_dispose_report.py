from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox
from ui.frmPcEtcDisposeReport import Ui_Dialog
from PySide6.QtCore import Qt
from datetime import datetime
from pathlib import Path
from openpyxl.styles import Font, Alignment, Border, Side
import openpyxl
import os

class PcEtcDisposeReportForm(QDialog):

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
        self.ui.btnExport.clicked.connect(self.export_dispose_report)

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

    def export_dispose_report(self):
        wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        ws = wb["廃棄履歴"]

        target_data = []
        desktop_list = []
        notebook_list = []

        for row in ws.iter_rows(min_row=2, values_only=True):
            vendor_date = row[14] # 業者引渡日
            device_type = row[9] # 形態

            if not vendor_date:
                target_data.append(row)

                if device_type == "デスクトップ":
                    desktop_list.append(row)

                elif device_type == "ノート":
                    notebook_list.append(row)

        print("対象件数", len(target_data))
        print("デスクトップ", len(desktop_list))
        print("ノート", len(notebook_list))
        print("合計", len(desktop_list) + len(notebook_list))

        desktop_summary = {}

        for row in desktop_list:
            key = (row[6], row[7], row[8])
            desktop_summary[key] = desktop_summary.get(key, 0) + 1

        for key, count in desktop_summary.items():
            print(key, count)

        notebook_summary = {}

        for row in notebook_list:
            key = (row[6], row[7], row[8])
            notebook_summary[key] = notebook_summary.get(key, 0) + 1

        for key, count in notebook_summary.items():
            print(key, count)

        desktop_total = sum(desktop_summary.values())
        notebook_total = sum(notebook_summary.values())

        print("デスクトップ総計", desktop_total)
        print("ノート総計", notebook_total)

        # PC等廃棄リスト出力
        # ファイル名作成
        current_date = datetime.now().strftime("%Y%m%d")
        file_name = f"PC等廃棄リスト_{current_date}.xlsx"

        # フルパス作成
        file_path = os.path.join(self.save_folder, file_name)

        # Workbook作成
        report_wb = openpyxl.Workbook()

        report_ws = report_wb.active
        report_ws.title = "PC等廃棄リスト"
        report_ws.oddFooter.right.text = file_name

        bold_font = Font(bold=True)

        thin_border = Border(
            left=Side(style="thin"),
            right=Side(style="thin"),
            top=Side(style="thin"),
            bottom=Side(style="thin")
        )

        report_ws.column_dimensions["A"].width = 3
        report_ws.column_dimensions["B"].width = 13
        report_ws.column_dimensions["C"].width = 15
        report_ws.column_dimensions["D"].width = 15
        report_ws.column_dimensions["E"].width = 8
        report_ws.column_dimensions["F"].width = 30

        report_ws.merge_cells("A1:F1")
        report_ws["A1"] = "PC等廃棄リスト"
        report_ws["A1"].font = Font(size=18, bold=True)

        report_ws["A3"] = "【デスクトップ】"
        report_ws["A3"].font = Font(size=12, bold=True)
        report_ws["B4"] = "メーカー"
        report_ws["B4"].font = bold_font
        report_ws["B4"].alignment = Alignment(horizontal="center")
        report_ws["C4"] = "機種"
        report_ws["C4"].font = bold_font
        report_ws["C4"].alignment = Alignment(horizontal="center")
        report_ws["D4"] = "型番"
        report_ws["D4"].font = bold_font
        report_ws["D4"].alignment = Alignment(horizontal="center")
        report_ws["E4"] = "台数"
        report_ws["E4"].font = bold_font
        report_ws["E4"].alignment = Alignment(horizontal="center")
        report_ws["F4"] = "備考"
        report_ws["F4"].font = bold_font
        report_ws["F4"].alignment = Alignment(horizontal="center")

        desktop_header_row = 4

        current_row = 5

        for key, count in desktop_summary.items():
            report_ws.cell(current_row, 2, key[0])
            report_ws.cell(current_row, 3, key[1])
            report_ws.cell(current_row, 4, key[2])
            report_ws.cell(current_row, 5, count)
            report_ws.cell(current_row, 6, "")

            current_row += 1

        desktop_end_row = current_row - 1

        for row in range(desktop_header_row, desktop_end_row + 1):
            for col in range(2, 7):
                report_ws.cell(row, col).border = thin_border

        desktop_total = sum(desktop_summary.values())

        report_ws.cell(current_row, 2, "総計")
        report_ws.cell(current_row, 5, desktop_total)

        report_ws.cell(current_row, 2).font = bold_font
        report_ws.cell(current_row, 5).font = bold_font

        current_row += 3

        report_ws.cell(current_row, 1, "【ノート】")
        report_ws.cell(current_row, 1).font = Font(size=12, bold=True)

        current_row += 1

        report_ws.cell(current_row, 2, "メーカー")
        report_ws.cell(current_row, 3, "機種")
        report_ws.cell(current_row, 4, "型番")
        report_ws.cell(current_row, 5, "台数")
        report_ws.cell(current_row, 6, "備考")

        for col in range(2, 7):
            report_ws.cell(current_row, col).font = bold_font

        for col in range(2, 7):
            report_ws.cell(current_row, col).alignment = Alignment(horizontal="center")

        notebook_header_row = current_row

        current_row += 1

        for key, count in notebook_summary.items():
            report_ws.cell(current_row, 2, key[0])
            report_ws.cell(current_row, 3, key[1])
            report_ws.cell(current_row, 4, key[2])
            report_ws.cell(current_row, 5, count)
            report_ws.cell(current_row, 6, "")

            current_row += 1

        notebook_end_row = current_row - 1

        for row in range(notebook_header_row, notebook_end_row + 1):
            for col in range(2, 7):
                report_ws.cell(row, col).border = thin_border

        notebook_total = sum(notebook_summary.values())

        report_ws.cell(current_row, 2, "総計")
        report_ws.cell(current_row, 5, notebook_total)

        report_ws.cell(current_row, 2).font = bold_font
        report_ws.cell(current_row, 5).font = bold_font

        current_row += 3

        report_ws.cell(current_row, 1, "【その他機器】")
        report_ws.cell(current_row, 1).font = Font(size=12, bold=True)

        current_row += 1

        other_equipment = self.ui.txtOtherEquipment.toPlainText()

        for item in other_equipment.splitlines():
            report_ws.cell(current_row, 2, item)
            current_row +=1

        grand_total = desktop_total + notebook_total

        current_row += 2

        report_ws.cell(current_row, 1, "【合計】")
        report_ws.cell(current_row, 1).font = Font(size=12, bold=True)        

        current_row += 1

        report_ws.cell(current_row, 2, "デスクトップ")
        report_ws.cell(current_row, 3, f"{desktop_total}台")

        current_row += 1

        report_ws.cell(current_row, 2, "ノート")
        report_ws.cell(current_row, 3, f"{notebook_total}台")

        current_row += 2

        report_ws.cell(current_row, 2, "総計")
        report_ws.cell(current_row, 2).font = bold_font
        report_ws.cell(current_row, 3, f"{grand_total}台")          

        # 保存
        report_wb.save(file_path)

        QMessageBox.information(self, "成功", f"PC等廃棄リストを出力しました。\n" f"保存先：\n" f"{self.save_folder}")

        print(file_path)

        self.ui.txtOtherEquipment.clear()    

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = PcEtcDisposeReportForm()
    window.show()

    sys.exit(app.exec())