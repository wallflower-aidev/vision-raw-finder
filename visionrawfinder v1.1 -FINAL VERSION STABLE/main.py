import sys
import os
import time
import csv

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QFileDialog,
    QLabel
)

from PySide6.QtGui import QIcon

from ui import create_ui
from worker import FinderWorker
from theme import STYLE



class VisionRAWFinder(QWidget):

    def __init__(self):

        super().__init__()


        self.setWindowTitle(
            "Vision RAW Finder v1.3"
        )

        self.resize(
            950,
            560
        )


        # ICON

# APP ICON
        # APP ICON FIX

        if getattr(sys, "frozen", False):

            base_path = sys._MEIPASS

        else:

            base_path = os.path.dirname(
                os.path.abspath(__file__)
            )


        icon_path = os.path.join(
            base_path,
            "assets",
            "vision_icon.ico"
        )


        if os.path.exists(icon_path):

            self.setWindowIcon(
                QIcon(icon_path)
            )


        self.eta_label = QLabel(
            "Speed: -- | ETA: --"
        )

        self.layout().addWidget(
            self.eta_label
        )


        self.worker = None

        self.start_time = 0
        self.total_files = 0



        self.jpg_btn.clicked.connect(
            lambda: self.select_folder(
                self.jpg_path
            )
        )


        self.raw_btn.clicked.connect(
            lambda: self.select_folder(
                self.raw_path
            )
        )


        self.output_btn.clicked.connect(
            lambda: self.select_folder(
                self.output_path
            )
        )


        self.export_txt_btn.clicked.connect(
            self.export_txt
        )


        self.export_csv_btn.clicked.connect(
            self.export_csv
        )


        self.start_btn.clicked.connect(
            self.start_process
        )


        self.open_btn.clicked.connect(
            self.open_output_folder
        )


        self.enable_drag_drop()



    # EXPORT TXT

    def export_txt(self):

        files = self.missing_list.toPlainText()


        if not files:

            self.status_label.setText(
                "No missing files to export."
            )

            return


        path = os.path.join(
            self.output_path.text(),
            "Missing_RAW_List.txt"
        )


        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(files)


        self.status_label.setText(
            "Missing RAW TXT exported."
        )



    # EXPORT CSV

    def export_csv(self):

        files = self.missing_list.toPlainText().splitlines()


        if not files:

            self.status_label.setText(
                "No missing files to export."
            )

            return


        path = os.path.join(
            self.output_path.text(),
            "Missing_RAW_Export.csv"
        )


        with open(
            path,
            "w",
            newline="",
            encoding="utf-8"
        ) as f:


            writer = csv.writer(f)


            writer.writerow(
                [
                    "Missing RAW"
                ]
            )


            for item in files:

                writer.writerow(
                    [
                        item
                    ]
                )


        self.status_label.setText(
            "Missing RAW CSV exported."
        )



    def select_folder(self,line_edit):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Folder"
        )


        if folder:

            line_edit.setText(
                folder
            )



    # DRAG DROP

    def enable_drag_drop(self):

        self.setAcceptDrops(True)



    def dragEnterEvent(self,event):

        if event.mimeData().hasUrls():

            event.acceptProposedAction()



    def dropEvent(self,event):

        files = event.mimeData().urls()


        if files:

            path = files[0].toLocalFile()


            if os.path.isdir(path):

                name = path.lower()


                if "jpg" in name or "jpeg" in name:

                    self.jpg_path.setText(path)


                elif "raw" in name or "arw" in name:

                    self.raw_path.setText(path)


                else:

                    self.output_path.setText(path)



    # START PROCESS

    def start_process(self):

        jpg = self.jpg_path.text().strip()
        raw = self.raw_path.text().strip()
        output = self.output_path.text().strip()



        if not jpg or not raw or not output:

            self.status_label.setText(
                "Please select all folders."
            )

            return



        self.start_time = time.time()


        self.progress_bar.setValue(
            0
        )


        self.start_btn.setEnabled(
            False
        )


        self.worker = FinderWorker(
            jpg,
            raw,
            output
        )


        self.worker.progress.connect(
            self.progress_bar.setValue
        )


        self.worker.status.connect(
            self.status_label.setText
        )


        self.worker.stats.connect(
            self.update_stats
        )


        self.worker.details.connect(
            self.update_details
        )


        self.worker.finished.connect(
            self.process_finished
        )


        self.worker.start()



    def update_details(
        self,
        scanned,
        total
    ):

        if scanned > 0:

            elapsed = time.time() - self.start_time


            speed = scanned / elapsed if elapsed else 0


            remaining = (
                (total-scanned)/speed
                if speed
                else 0
            )


            self.eta_label.setText(
                f"Speed: {speed:.1f} files/sec | ETA: {int(remaining//60):02d}:{int(remaining%60):02d}"
            )



    def update_stats(
        self,
        total_jpg,
        scanned,
        matched,
        copied
    ):


        self.jpg_count.setText(
            f"📸 Total JPG : {total_jpg}"
        )


        self.raw_count.setText(
            f"📁 RAW Scanned : {scanned}"
        )


        self.match_count.setText(
            f"✅ Matched : {matched}"
        )


        self.copy_count.setText(
            f"📦 Copied : {copied}"
        )



    def process_finished(self,message):

        self.progress_bar.setValue(
            100
        )


        self.status_label.setText(
            message
        )


        self.start_btn.setEnabled(
            True
        )



    def open_output_folder(self):

        folder = self.output_path.text().strip()


        if os.path.exists(folder):

            os.startfile(folder)




if __name__ == "__main__":

    app = QApplication(
        sys.argv
    )


    window = VisionRAWFinder()


    window.show()


    sys.exit(
        app.exec()
    )