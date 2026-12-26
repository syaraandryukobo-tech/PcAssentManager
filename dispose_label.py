from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox
from ui.frmDisposeLabel import Ui_Dialog
from PySide6.QtCore import Qt
from datetime import datetime
from pathlib import Path
from docx import Document
from copy import deepcopy
from docx.shared import Pt
from docx.oxml.ns import qn
import openpyxl

class DisposeLabelForm(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.loadInitialDate()

        count = self.get_target_count()
        self.ui.lblTargetCount.setText(f"{count} 件")

        # ボタンのデフォルト解除
        self.ui.btnExport.setAutoDefault(False)
        self.ui.btnExport.setDefault(False)

        self.ui.btnClose.setAutoDefault(False)
        self.ui.btnClose.setDefault(False)

        # 参照ボタン
        self.ui.btnBrowseFolder.clicked.connect(self.selectFolder)

        # 出力ボタン
        self.ui.btnExport.clicked.connect(self.export_dispose_label)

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

    def get_target_count(self):
        wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        ws = wb["廃棄履歴"]
        count = 0

        for row in range(2, ws.max_row + 1):
            label_output_date = ws.cell(row, 14).value

            if not label_output_date:
                count += 1  

        return count

    def get_label_date(self):
        wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        ws = wb["廃棄履歴"]
        label_list = []

        for row in range(2, ws.max_row + 1):
            label_output_date = ws.cell(row, 14).value

            if label_output_date is None or str(label_output_date).strip() == "":
                label_list.append(row)

        return label_list


    def export_dispose_label(self):
        label_list = self.get_label_date()

        print("抽出件数", len(label_list))

        # 出力対象が0件の場合
        if not label_list:
            print("0件なので処理終了")
            QMessageBox.information(self, "確認", "出力対象データがありません。")
            return

        wb = openpyxl.load_workbook("Excel/pc_list.xlsx")
        ws = wb["廃棄履歴"]

        # テンプレートの場所
        template_path = Path("Template/廃棄パソコンラベルテンプレート.docx")

        # フォームで指定された保存先
        save_folder = Path(self.ui.lblSaveFolder.text())

        # 出力ファイル名
        current_date = datetime.now().strftime("%Y%m%d")
        file_name = f"廃棄パソコンラベル_{current_date}.docx"

        # 保存先のフルパス
        save_path = save_folder / file_name

        # Wordテンプレート読込
        doc = Document(template_path)
        table =doc.tables[0]

        # 空のテンプレート表を保存しておく
        template_table = deepcopy(table._tbl)

        for index, row in enumerate(label_list):
            location = ws.cell(row, 4).value
            department = ws.cell(row, 5).value or ""
            user_name = ws.cell(row, 6).value or ""
            pc_name = ws.cell(row, 3).value
            pc_type = ws.cell(row, 10).value
            maker = ws.cell(row, 7).value
            model = ws.cell(row, 8).value
            model_number = ws.cell(row, 9).value

            print(location, department, user_name)
            print(pc_name, pc_type)
            print(maker, model, model_number)
            print("---------------------")

            # 12件ごとに新しいページを作成
            if index > 0 and index % 12 == 0:
                # doc.add_page_break()

                # 空のテンプレート表を複製
                new_table = deepcopy(template_table)

                # Word文書へ表を追加
                doc.element.body.insert_element_before(new_table, "w:sectPr")

                table = doc.tables[-1]

            # 配置位置を計算
            position = index % 12
            table_row = position // 2
            table_col = position % 2

            # Wordのセルへ書き込み
            cell = table.cell(table_row, table_col)

            # セルの内容を初期化
            cell.text = ""

            # 1行目：拠点・所属・氏名
            p = cell.add_paragraph()
            p.add_run(f"{location}  ") .bold = True
            p.add_run(f"{department}  ") .bold = True 
            p.add_run(str(user_name))

            # 2行目：端末名・形態
            p = cell.add_paragraph()
            p.add_run(f"{pc_name}  ") .bold = True                  
            p.add_run(str(pc_type))

            # 3行目：メーカー・機種・型番
            p = cell.add_paragraph()
            p.add_run(f"{maker}  {model}  {model_number}")

            # セル内の段落書式を設定
            for p in cell.paragraphs:

                # 行間を固定値20pt
                p.paragraph_format.line_spacing = Pt(20)

                # 左右インデントを約1文字分
                p.paragraph_format.left_indent = Pt(12)
                p.paragraph_format.right_indent = Pt(12)

                # 段落前後の間隔を0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)

                # フォント設定
                for run in p.runs:
                    run.font.name = "游ゴシック"
                    run.font.size = Pt(12)

                    # 日本語フォントの指定
                    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "游ゴシック")

        # 最後の表の後ろに空白段落を追加
        last_paragraph = doc.add_paragraph()

        # 最後の高さを1ptに設定
        last_paragraph.paragraph_format.line_spacing = Pt(1)
        last_paragraph.paragraph_format.space_before = Pt(0)        
        last_paragraph.paragraph_format.space_after = Pt(0)

        # フォントサイズも1ptに設定
        last_paragraph.add_run(" ").font.size = Pt(1)

        # Wordファイル保存
        try:
            doc.save(save_path)

        except FileNotFoundError:
            QMessageBox.warning(self, "保存エラー", "指定された保存先フォルダが見つかりません。\n" "保存先を確認してください。")
            return

        except Exception as e:
            QMessageBox.critical(self, "エラー", f"Wordファイルの保存に失敗しました。 \n{e}")
            return

        # ラベル出力日を廃棄履歴へ登録
        today = datetime.now().date().strftime("%Y/%m/%d")

        for row in label_list:
            ws.cell(row, 14).value = today

        # Excelファイル保存
        wb.save("Excel/pc_list.xlsx")

        QMessageBox.information(self, "成功", f"廃棄パソコンラベルを出力しました。\n" f"保存先：\n" f"{self.save_folder}")

        print("ラベル出力日を登録しました。")

        # 出力対象件数を再取得して表示
        count = self.get_target_count()
        self.ui.lblTargetCount.setText(f"{count} 件")

    def closeWindow(self):
        self.close()

        if self.parent():
            self.parent().show()
            
if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    window = DisposeLabelForm()
    window.show()

    sys.exit(app.exec())