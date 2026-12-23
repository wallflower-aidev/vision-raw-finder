from PySide6.QtCore import QThread, Signal

from finder import find_matching_raws


class FinderWorker(QThread):

    # Progress percentage
    progress = Signal(int)

    # Live status text
    status = Signal(str)

    # Final result
    finished = Signal(str)

    # JPG, RAW scanned, matched, copied
    stats = Signal(int, int, int, int)

    # processed, total (ETA ke liye)
    details = Signal(int, int)

    # Missing files list
    missing_files = Signal(list)


    def __init__(
        self,
        jpg_folder,
        raw_folder,
        output_folder
    ):

        super().__init__()

        self.jpg_folder = jpg_folder
        self.raw_folder = raw_folder
        self.output_folder = output_folder



    def run(self):

        try:

            copied, missing = find_matching_raws(

                self.jpg_folder,

                self.raw_folder,

                self.output_folder,

                self.progress.emit,

                self.status.emit,

                self.stats.emit,

                self.details.emit,

                self.missing_files.emit

            )


            self.finished.emit(

                "Done!\n\n"
                f"Copied RAW : {copied}\n"
                f"Missing RAW : {missing}\n\n"
                "Missing_RAW_Report.csv has been created."

            )


        except Exception as e:

            self.finished.emit(

                f"Error : {str(e)}"

            )