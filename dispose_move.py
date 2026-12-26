from PySide6.QtWidgets import QDialog,QMessageBox,QTableWidgetItem,QAbstractItemView
from PySide6.QtCore import Qt
from ui.frmDisposeMove import Ui_Dialog
from datetime import datetime
import openpyxl
import os

class DisposeMoveForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.txtTerminalName.setFocus()
        self.ui.lblManageNo.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        # ボタンのデフォルト解除
        self.ui.btnClose.setAutoDefault(False)
        self.ui.btnClose.setDefault(False)

        # 検索ボタン
        self.ui.btnSearch.clicked.connect(self.searchDispose)

        # 廃棄履歴へ移動ボタン
        self.ui.btnDisposeMove.clicked.connect(self.updateDispose)

        # 閉じるボタン
        self.ui.btnClose.clicked.connect(self.closeWindow)

        # テーブル初期化
        self.initTable()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            event.ignore()
            return
        super().keyPressEvent(event)

    def searchDispose(self):
        terminal_name = self.ui.txtTerminalName.text().strip().lower()
        userName =self.ui.txtUserName.text().strip()

        try:
            wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
            ws = wb["パソコン発番表"]
            print("Excel読込成功")
            print("シート取得成功")

        except Exception as e:
            QMessageBox.critical(self,"エラー",f"Excel読込エラー\n{e}")

        print("拠点：", terminal_name)
        print("氏名：", userName)

        searchCount = 0

        # 検索結果クリア
        self.ui.tblDisposeMove.setRowCount(0)

        for row in ws.iter_rows(min_row=2, values_only=True):
            # 端末名チェック
            if terminal_name != "" and terminal_name not in str(row[1]).lower():
                continue

            # 氏名チェック
            if userName != "" and userName not in str(row[4]):
                continue

            searchCount += 1

            print(row)

            rowPosition = self.ui.tblDisposeMove.rowCount()
            self.ui.tblDisposeMove.insertRow(rowPosition)

            manage_no = QTableWidgetItem(str(row[0]))
            manage_no.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblDisposeMove.setItem(rowPosition, 0,manage_no)

            self.ui.tblDisposeMove.setItem(rowPosition, 1, QTableWidgetItem(str(row[1])))

            if row[4] is None:
                user_name_text = ""
            else:
                user_name_text = str(row[4])

            user_name = QTableWidgetItem(user_name_text)
            self.ui.tblDisposeMove.setItem(rowPosition, 2, user_name)

            self.ui.tblDisposeMove.setItem(rowPosition, 3, QTableWidgetItem(str(row[6])))

        totalCount =ws.max_row -1

        if searchCount == 0:
            self.ui.tblDisposeMove.setRowCount(1)
            self.ui.tblDisposeMove.setSpan(0, 0, 1, 4)
            item = QTableWidgetItem("該当するデータはありません")
            self.ui.tblDisposeMove.setItem(0, 0, item)

        print("検索件数：", searchCount)
        print("総件数：", totalCount)

        self.ui.lblResultCount.setText(f"{searchCount}件／全{totalCount}件")

        wb.close()

    def initTable(self):
        headers = [
            "管理番号",
            "端末名",
            "氏名",
            "拠点"
        ]

        self.ui.tblDisposeMove.setHorizontalHeaderLabels(headers)
        self.ui.tblDisposeMove.setRowCount(0)
        self.ui.tblDisposeMove.setColumnWidth(0, 60) #  管理番号
        self.ui.tblDisposeMove.setColumnWidth(1, 110) # 端末名
        self.ui.tblDisposeMove.setColumnWidth(2, 100) # 氏名
        self.ui.tblDisposeMove.setColumnWidth(3, 90) # 拠点

        self.ui.tblDisposeMove.setSelectionBehavior(QAbstractItemView.SelectRows)

        self.ui.tblDisposeMove.setEditTriggers(QAbstractItemView.NoEditTriggers)

        # 行選択時イベント
        self.ui.tblDisposeMove.itemSelectionChanged.connect(self.selectDisposePc)

    def selectDisposePc(self):
        row = self.ui.tblDisposeMove.currentRow()

        if row < 0:
            return

        manage_no = self.ui.tblDisposeMove.item(row,0).text()
        self.selected_manage_no = manage_no

        print("管理番号：", manage_no)

        wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        ws = wb["パソコン発番表"]

        for row in range(2, ws.max_row + 1):
            if str(ws.cell(row=row, column=1).value) == manage_no:
                self.ui.lblManageNo.setText(manage_no)
                self.ui.lblTerminalName.setText(str(ws.cell(row=row, column=2).value))

                if ws.cell(row=row, column=5).value is None:
                    user_name_text = ""
                else:
                    user_name_text = str(ws.cell(row=row, column=5).value)

                self.ui.lblUserName.setText(user_name_text)

                self.ui.lblLocation.setText(str(ws.cell(row=row, column=7).value))

    def updateDispose(self):
        manage_no = self.selected_manage_no

        if self.ui.lblManageNo.text() == "○○":
            QMessageBox.warning(self, "警告", "パソコン情報を選択してください。")
            return

        excel_path = os.path.join("Excel", "pc_list.xlsx")
        wb = openpyxl.load_workbook(excel_path)
        pc_ws = wb["パソコン発番表"]

        for row in range(2, pc_ws.max_row + 1):
            if str(pc_ws.cell(row=row, column=1).value) == manage_no:
                delete_row = row
                manage_no = pc_ws.cell(row=row, column=1).value
                terminal_name = pc_ws.cell(row=row, column=2).value
                user_name = pc_ws.cell(row=row, column=5).value or ""
                department = pc_ws.cell(row=row, column=6).value or ""
                location =pc_ws.cell(row=row, column=7).value
                maker = pc_ws.cell(row=row, column=9).value
                model =pc_ws.cell(row=row, column=10).value
                model_no = pc_ws.cell(row=row, column=11).value
                form_type = pc_ws.cell(row=row, column=12).value
                serial_no = pc_ws.cell(row=row, column=13).value
                start_date = pc_ws.cell(row=row, column=14).value

                if isinstance(start_date, datetime):
                    start_date = start_date.strftime("%Y/%m/%d")

                old_remarks = pc_ws.cell(row=row, column=15).value or ""

                print("管理番号：", manage_no)
                print("端末名：", terminal_name)
                print("氏名：", user_name)
                print("所属：", department)
                print("拠点：", location)
                print("メーカー：", maker)
                print("機種：", model)
                print("型番：", model_no)
                print("形態：", form_type)
                print("シリアル番号：", serial_no)
                print("使用開始日：", start_date)
                print("備考：", old_remarks)

                break

        # reply = QMessageBox.question(self, "確認", "選択したパソコンを廃棄履歴へ移動します。 \n\nよろしいですか？", QMessageBox.Yes | QMessageBox.No, QMessageBox.No)

        # if reply == QMessageBox.No:
        #     return

        msg = QMessageBox(self)
        msg.setWindowTitle("確認")
        msg.setText("選択したパソコンを廃棄履歴へ移動します。 \n\nよろしいですか？")

        btn_yes = msg.addButton("はい", QMessageBox.YesRole)
        btn_no = msg.addButton("いいえ", QMessageBox.NoRole)

        msg.exec()

        if msg.clickedButton() == btn_no:
            return

        dispose_ws = wb["廃棄履歴"]

        dispose_no = dispose_ws.max_row
        write_row = dispose_ws.max_row + 1

        dispose_ws.cell(row=write_row, column=1, value=dispose_no)
        dispose_ws.cell(row=write_row, column=2, value=manage_no)
        dispose_ws.cell(row=write_row, column=3, value=terminal_name)
        dispose_ws.cell(row=write_row, column=4, value=location)
        dispose_ws.cell(row=write_row, column=5, value=department)
        dispose_ws.cell(row=write_row, column=6, value=user_name)
        dispose_ws.cell(row=write_row, column=7, value=maker)
        dispose_ws.cell(row=write_row, column=8, value=model)
        dispose_ws.cell(row=write_row, column=9, value=model_no)
        dispose_ws.cell(row=write_row, column=10, value=form_type)
        dispose_ws.cell(row=write_row, column=11, value=serial_no)
        dispose_ws.cell(row=write_row, column=12, value=start_date)

        new_remarks = self.ui.txtRemarks.toPlainText().strip()

        if old_remarks and new_remarks:
            remarks = f"{old_remarks}/{new_remarks}"
        elif old_remarks:
            remarks = old_remarks
        else:
            remarks = new_remarks

        dispose_ws.cell(row=write_row, column=16, value=remarks)

        pc_ws.delete_rows(delete_row)

        QMessageBox.information(self, "成功", "パソコン発番表から廃棄履歴へ移動しました。")
        wb.save(excel_path)

        self.clearDisposeMoveArea()
        self.searchDispose()

    def clearDisposeMoveArea(self):

        self.ui.lblManageNo.setText("○○")
        self.ui.lblTerminalName.setText("○○○○○○○")
        self.ui.lblUserName.setText("○○○○○○")
        self.ui.lblLocation.setText("○○○○○")

        self.ui.txtRemarks.clear()

        self.selected_manage_no = None

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = DisposeMoveForm()
    window.show()

    sys.exit(app.exec())