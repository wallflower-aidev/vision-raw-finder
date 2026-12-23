from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QProgressBar,
    QWidget,
    QTextEdit
)

from PySide6.QtCore import Qt



def create_ui(window):

    main_layout = QVBoxLayout()

    main_layout.setSpacing(12)



    # HEADER

    title = QLabel(
        "📷 Vision RAW Finder v1.3"
    )

    title.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )

    title.setStyleSheet("""
    QLabel {
        font-size:22px;
        font-weight:bold;
        color:#2196F3;
    }
    """)


    subtitle = QLabel(
        "Sony ARW RAW Matching & Recovery Tool"
    )

    subtitle.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )


    main_layout.addWidget(title)
    main_layout.addWidget(subtitle)



    # FOLDER ROWS

    row1 = QHBoxLayout()

    window.jpg_path = QLineEdit()

    window.jpg_path.setPlaceholderText(
        "Client JPG Folder"
    )

    window.jpg_btn = QPushButton(
        "Browse JPG"
    )

    row1.addWidget(window.jpg_path)
    row1.addWidget(window.jpg_btn)



    row2 = QHBoxLayout()

    window.raw_path = QLineEdit()

    window.raw_path.setPlaceholderText(
        "RAW Folder (.ARW)"
    )

    window.raw_btn = QPushButton(
        "Browse RAW"
    )

    row2.addWidget(window.raw_path)
    row2.addWidget(window.raw_btn)



    row3 = QHBoxLayout()

    window.output_path = QLineEdit()

    window.output_path.setPlaceholderText(
        "Output Folder"
    )

    window.output_btn = QPushButton(
        "Browse Output"
    )

    row3.addWidget(window.output_path)
    row3.addWidget(window.output_btn)



    # PROGRESS

    window.progress_bar = QProgressBar()

    window.status_label = QLabel(
        "Ready..."
    )

    window.status_label.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )



    # ADVANCED STATS

    stats_layout = QHBoxLayout()


    window.jpg_count = QLabel(
        "📸 Total JPG : 0"
    )


    window.raw_count = QLabel(
        "📁 Total RAW : 0"
    )


    window.match_count = QLabel(
        "✅ Matched : 0"
    )


    window.missing_count = QLabel(
        "❌ Missing : 0"
    )


    window.copy_count = QLabel(
        "📦 Copied : 0"
    )


    window.match_rate = QLabel(
        "🎯 Match Rate : 0%"
    )



    stats_layout.addWidget(
        window.jpg_count
    )

    stats_layout.addWidget(
        window.raw_count
    )

    stats_layout.addWidget(
        window.match_count
    )

    stats_layout.addWidget(
        window.missing_count
    )

    stats_layout.addWidget(
        window.copy_count
    )

    stats_layout.addWidget(
        window.match_rate
    )



    # MISSING PANEL

    missing_title = QLabel(
        "❌ Missing RAW Files"
    )


    missing_title.setStyleSheet("""
    QLabel {
        font-weight:bold;
        color:#2196F3;
    }
    """)



    window.missing_list = QTextEdit()

    window.missing_list.setReadOnly(
        True
    )


    window.missing_list.setPlaceholderText(
        "Missing files will appear here..."
    )


    window.missing_list.setMaximumHeight(
        120
    )



    # EXPORT BUTTONS

    export_layout = QHBoxLayout()


    window.export_txt_btn = QPushButton(
        "📄 Export TXT"
    )


    window.export_csv_btn = QPushButton(
        "📊 Export CSV"
    )


    export_layout.addWidget(
        window.export_txt_btn
    )

    export_layout.addWidget(
        window.export_csv_btn
    )



    # MAIN BUTTONS

    button_layout = QHBoxLayout()


    window.start_btn = QPushButton(
        "🚀 START FINDING"
    )


    window.open_btn = QPushButton(
        "📂 OPEN OUTPUT"
    )


    button_layout.addWidget(
        window.start_btn
    )


    button_layout.addWidget(
        window.open_btn
    )



    # ADD ALL

    main_layout.addLayout(
        row1
    )

    main_layout.addLayout(
        row2
    )

    main_layout.addLayout(
        row3
    )


    main_layout.addWidget(
        window.progress_bar
    )


    main_layout.addWidget(
        window.status_label
    )


    main_layout.addLayout(
        stats_layout
    )


    main_layout.addWidget(
        missing_title
    )


    main_layout.addWidget(
        window.missing_list
    )


    main_layout.addLayout(
        export_layout
    )


    main_layout.addLayout(
        button_layout
    )


    window.setLayout(
        main_layout
    )