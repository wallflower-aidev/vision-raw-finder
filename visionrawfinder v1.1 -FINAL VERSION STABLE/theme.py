STYLE = """

QWidget {

    background-color: #121212;
    color: #eeeeee;
    font-family: "Segoe UI";
    font-size: 10pt;

}


/* Header */

QLabel {

    color: #dddddd;

}


/* Input boxes */

QLineEdit {

    background-color: #1b1b1b;

    border: 1px solid #333333;

    border-radius: 10px;

    padding: 10px;

    color: white;

}


QLineEdit:focus {

    border: 1px solid #2196F3;

}



/* Buttons */

QPushButton {

    background-color: #2196F3;

    color: white;

    border-radius: 10px;

    padding: 10px 18px;

    font-weight: bold;

}


QPushButton:hover {

    background-color: #42A5F5;

}


QPushButton:pressed {

    background-color: #1976D2;

}



/* Progress */

QProgressBar {

    background-color: #1e1e1e;

    border-radius: 10px;

    height: 24px;

    text-align: center;

    border: 1px solid #333333;

}


QProgressBar::chunk {

    background-color: #2196F3;

    border-radius: 10px;

}



/* Missing panel */

QTextEdit {

    background-color: #1b1b1b;

    border: 1px solid #333333;

    border-radius: 10px;

    padding: 8px;

    color: white;

}

"""