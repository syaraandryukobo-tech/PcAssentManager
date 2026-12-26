from PySide6.QtWidgets import QDialog,QMessageBox,QTableWidgetItem,QAbstractItemView
from PySide6.QtCore import Qt
from ui.frmDisposeHistory import Ui_Dialog
from date_util import convert_date
import openpyxl
import os

class DisposeHistoryForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.cmbProcessType.setFocus()
        self.ui.txtEraseDate.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        # ボタンのデフォルト解除
        self.ui.btnSelectAll.setAutoDefault(False)
        self.ui.btnSelectAll.setDefault(False)        
        self.ui.btnClearAll.setAutoDefault(False)
        self.ui.btnClearAll.setDefault(False)        
        self.ui.btnEraseRegister.setAutoDefault(False)
        self.ui.btnEraseRegister.setDefault(False)       
        self.ui.btnClose.setAutoDefault(False)
        self.ui.btnClose.setDefault(False)

        # コンボボックスの手入力可否
        self.ui.cmbProcessType.setEditable(False)

        # 全選択ボタン
        self.ui.btnSelectAll.clicked.connect(self.selectAll)

        # 全解除ボタン 
        self.ui.btnClearAll.clicked.connect(self.clearAll)

        # 登録ボタン
        self.ui.btnEraseRegister.clicked.connect(self.eraseRegister)
        self.ui.btnHandOverRegister.clicked.connect(self.handoverRegister)

        # 閉じるボタン
        self.ui.btnClose.clicked.connect(self.closeWindow)

        # コンボボックス初期化
        self.initComboBox() 

        self.ui.cmbProcessType.setCurrentIndex(0)
        self.ui.stkDisposeHistory.setCurrentIndex(0)

        # テーブル初期化
        self.initTable_EraseDate()
        self.initTable_HandOver()

        # 初期表示
        self.changeProcessType()

    def initComboBox(self):
        process_types = [
            "データ消去日入力",
            "業者引渡日入力"
        ]

        # 処理区分
        self.ui.cmbProcessType.clear()
        self.ui.cmbProcessType.addItems(process_types)

        self.ui.cmbProcessType.currentTextChanged.connect(self.changeProcessType) 

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            event.ignore()
            return
        super().keyPressEvent(event)

    def changeProcessType(self):
        print("changeProcessType実行")
        print(self.ui.cmbProcessType.currentText())

        if self.ui.cmbProcessType.currentText() == "データ消去日入力":
            print("データ消去日入力")
            self.ui.stkDisposeHistory.setCurrentIndex(0)
            self.loadDeleteDateList()

        elif self.ui.cmbProcessType.currentText() == "業者引渡日入力":
            self.ui.stkDisposeHistory.setCurrentIndex(1)
            self.loadVendorList()

    def loadDeleteDateList(self):
        print("loadDeleteDateList開始")
        try:
            wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
            ws = wb["廃棄履歴"]
            print("Excel読込成功")
            print("シート取得成功")

        except Exception as e:
            QMessageBox.critical(self,"エラー",f"Excel読込エラー\n{e}")

        # 検索結果クリア
        self.ui.tblEraseDate.setRowCount(0)

        for row in ws.iter_rows(min_row=2, values_only=True):
            data_delete_date = row[12]

            if data_delete_date not in (None, ""):
                continue

            rowPosition = self.ui.tblEraseDate.rowCount()
            self.ui.tblEraseDate.insertRow(rowPosition)

            dispose_no = QTableWidgetItem(str(row[0]))
            dispose_no.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblEraseDate.setItem(rowPosition, 0,dispose_no)
            manage_no = QTableWidgetItem(str(row[1]))
            manage_no.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblEraseDate.setItem(rowPosition, 1,manage_no)

            self.ui.tblEraseDate.setItem(rowPosition, 2, QTableWidgetItem(str(row[2])))

            if row[5] is None:
                user_name_text = ""
            else:
                user_name_text = str(row[5])

            user_name = QTableWidgetItem(user_name_text)
            self.ui.tblEraseDate.setItem(rowPosition, 3, user_name)

    def initTable_EraseDate(self):
        headers = [
            "廃棄番号",
            "管理番号",
            "端末名",
            "氏名"
        ]

        self.ui.tblEraseDate.setHorizontalHeaderLabels(headers)
        self.ui.tblEraseDate.setRowCount(0)
        self.ui.tblEraseDate.setColumnWidth(0, 60) # 廃棄番号
        self.ui.tblEraseDate.setColumnWidth(1, 60) #  管理番号
        self.ui.tblEraseDate.setColumnWidth(2, 110) # 端末名
        self.ui.tblEraseDate.setColumnWidth(3, 100) # 氏名

        self.ui.tblEraseDate.setSelectionBehavior(QAbstractItemView.SelectRows)

        self.ui.tblEraseDate.setEditTriggers(QAbstractItemView.NoEditTriggers)

        # 行選択時イベント
        self.ui.tblEraseDate.itemSelectionChanged.connect(self.selectEranseDatePc)

    def selectEranseDatePc(self):
        row = self.ui.tblEraseDate.currentRow()

        if row < 0:
            return

        dispose_no = self.ui.tblEraseDate.item(row,0).text()
        self.selected_dispose_no = dispose_no

        print("管理番号：", dispose_no)

        excel_path = os.path.join("Excel", "pc_list.xlsx")
        wb = openpyxl.load_workbook(excel_path)
        ws = wb["廃棄履歴"]

        for row in range(2, ws.max_row + 1):
            if str(ws.cell(row=row, column=1).value) == dispose_no:
                self.ui.lblDisposeNo.setText(dispose_no)
                self.ui.lblManageNo.setText(str(ws.cell(row=row, column=2).value))
                self.ui.lblTerminalName.setText(str(ws.cell(row=row, column=3).value))

                if ws.cell(row=row, column=6).value is None:
                    user_name_text = ""
                else:
                    user_name_text = str(ws.cell(row=row, column=6).value)

                self.ui.lblUserName.setText(user_name_text)

    def eraseRegister(self):
        print("更新対象")
        print(self.selected_dispose_no)

        dispose_no = self.selected_dispose_no
        # erasedate_date = self.ui.txtEraseDate.text()
        # erasedate_date_value = datetime.strptime(erasedate_date, "%Y/%m/%d")

        # print(erasedate_date_value)

        erasedate_date = self.ui.txtEraseDate.text()

        erasedate_date_value = convert_date(erasedate_date)

        excel_path = os.path.join("Excel","pc_list.xlsx")
        wb = openpyxl.load_workbook(excel_path)
        ws = wb["廃棄履歴"]

        target_row = None

        for row in range(2, ws.max_row + 1):
            excel_dispose_no = ws.cell(row=row,column=1).value

            print("Excel：", excel_dispose_no, "選択：", dispose_no)

            if str(excel_dispose_no) == str(dispose_no):
                target_row = row
                break

        if target_row is not None:
            ws.cell(row=target_row, column=13, value=erasedate_date_value)
            ws.cell(row=target_row, column=13).number_format = "yyyy/m/d"

            QMessageBox.information(self,"成功","登録できました。")

        wb.save(excel_path)    

        self.clearEditArea()
        self.loadDeleteDateList()

    def clearEditArea(self):
        self.ui.lblDisposeNo.setText("○○")
        self.ui.lblManageNo.setText("○○")
        self.ui.lblTerminalName.setText("○○○○○○○")
        self.ui.lblUserName.setText("○○○○○○")
        self.ui.txtEraseDate.clear()
        self.selected_dispose_no = None

    def loadVendorList(self):
        try:
            wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
            ws = wb["廃棄履歴"]
            print("Excel読込成功")
            print("シート取得成功")

        except Exception as e:
            QMessageBox.critical(self,"エラー",f"Excel読込エラー\n{e}")

        # 検索結果クリア
        self.ui.tblHandOver.setRowCount(0)

        for row in ws.iter_rows(min_row=2, values_only=True):
            data_delete_date = row[12]
            vender_date = row[14]

            # データ消去日未入力は対象外
            if data_delete_date in (None, ""):
                continue

            # 業者引渡日入力済は対象外
            if vender_date not in (None, ""):
                continue

            rowPosition = self.ui.tblHandOver.rowCount()
            self.ui.tblHandOver.insertRow(rowPosition)

            check_item = QTableWidgetItem()
            check_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable)
            check_item.setCheckState(Qt.Unchecked)
            check_item.setTextAlignment(Qt.AlignCenter)
            self.ui.tblHandOver.setItem(rowPosition, 0, check_item)

            print(check_item.checkState())

            dispose_no = QTableWidgetItem(str(row[0]))
            dispose_no.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblHandOver.setItem(rowPosition, 1,dispose_no)
            manage_no = QTableWidgetItem(str(row[1]))
            manage_no.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblHandOver.setItem(rowPosition, 2,manage_no)

            self.ui.tblHandOver.setItem(rowPosition, 3, QTableWidgetItem(str(row[2])))

            if row[5] is None:
                user_name_text = ""
            else:
                user_name_text = str(row[5])

            user_name = QTableWidgetItem(user_name_text)
            self.ui.tblHandOver.setItem(rowPosition, 4, user_name)        

            erase_date_text = row[12].strftime("%Y/%m/%d")

            erase_date = QTableWidgetItem(erase_date_text)
            erase_date.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            self.ui.tblHandOver.setItem(rowPosition, 5, erase_date)

    def initTable_HandOver(self):
        headers = [
            "選択",
            "廃棄番号",
            "管理番号",
            "端末名",
            "氏名",
            "データ消去日"
        ]

        self.ui.tblHandOver.setHorizontalHeaderLabels(headers)
        self.ui.tblHandOver.setRowCount(0)
        self.ui.tblHandOver.setColumnCount(6)
        self.ui.tblHandOver.setColumnWidth(0, 30) # 選択
        self.ui.tblHandOver.setColumnWidth(1, 60) # 廃棄番号
        self.ui.tblHandOver.setColumnWidth(2, 60) #  管理番号
        self.ui.tblHandOver.setColumnWidth(3, 110) # 端末名
        self.ui.tblHandOver.setColumnWidth(4, 100) # 氏名
        self.ui.tblHandOver.setColumnWidth(5, 80) # データ消去日

        # スタイルシートでチェック状態を明示的に設定
        self.ui.tblHandOver.setStyleSheet("""
        QTableWidget {
        background-color: white;
        }
        QTableWidget::item {
        background-color: white;
        }
        QTableWidget::indicator {
        width: 16px;
        height: 16px;
        }
        QTableWidget::indicator:unchecked {
        background-color: white;
        border: 1px solid #666;
        }
        QTableWidget::indicator:checked {
        background-color: #4CAF50;
        border: 1px solid #666;
        }
        """)

        self.ui.tblHandOver.setSelectionBehavior(QAbstractItemView.SelectItems)

        self.ui.tblHandOver.setEditTriggers(QAbstractItemView.NoEditTriggers)

    def selectAll(self):
        for row in range(self.ui.tblHandOver.rowCount()):

            item = self.ui.tblHandOver.item(row, 0)

            if item is not None:
                item.setCheckState(Qt.Checked)

    def clearAll(self):
        for row in range(self.ui.tblHandOver.rowCount()):

            item = self.ui.tblHandOver.item(row, 0)

            if item is not None:
                item.setCheckState(Qt.Unchecked)

    def handoverRegister(self):
        vendor_date = self.ui.txtHandOverDate.text()

        checked = False

        for row in range(self.ui.tblHandOver.rowCount()):

            item = self.ui.tblHandOver.item(row, 0)

            if item.checkState() == Qt.Checked:
                checked = True
                break

        if not checked:
            QMessageBox.warning(self, "警告", "登録したいパソコン情報を選択してください。")
            return

        vendor_date_value = convert_date(vendor_date)

        excel_path = os.path.join("Excel","pc_list.xlsx")
        wb = openpyxl.load_workbook(excel_path)
        ws = wb["廃棄履歴"]

        for row in range(self.ui.tblHandOver.rowCount()):

            item = self.ui.tblHandOver.item(row, 0)

            if item.checkState() != Qt.Checked:
                continue

            dispose_no = self.ui.tblHandOver.item(row, 1).text()

            print("更新対象：", dispose_no)

            for excel_row in range(2, ws.max_row + 1):
                excel_dispose_no = ws.cell(row=excel_row,column=1).value

                if str(excel_dispose_no) == str(dispose_no):
                    target_row = excel_row
                    break

            if target_row is not None:
                ws.cell(row=target_row, column=15, value=vendor_date_value)
                ws.cell(row=target_row, column=15).number_format = "yyyy/m/d"

        QMessageBox.information(self,"成功","登録できました。")

        wb.save(excel_path)    

        self.clearHandOver()
        self.loadVendorList()

    def clearHandOver(self):
        self.ui.txtHandOverDate.clear()

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = DisposeHistoryForm()
    window.show()

    sys.exit(app.exec())