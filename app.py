import sys
import sqlite3
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, 
                               QWidget, QTabWidget, QTableWidget, 
                               QTableWidgetItem, QVBoxLayout, QHBoxLayout,
                               QFormLayout)
from reading_list import ReadingList
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from listclasses2 import Base, Book




class MainApp(QMainWindow):
    def __init__(self, session, table):
        super().__init__()

        container = QWidget()
        self.setCentralWidget(container)

        layout = QVBoxLayout(container)

        tab_widget = QTabWidget()
        tab_widget.addTab(ReadingList(self, session, table), "Reading List")
        layout.addWidget(tab_widget)

        self.setWindowTitle("Main App")
        self.setGeometry(2560/8, 1440/4, 2560/2, 1440/2)
        self.setLayout(layout)        



     
if __name__ ==  "__main__":
    
    app = QApplication()

    engine = create_engine("sqlite:///tables.db")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        window = MainApp(session, Book)
        window.show()
        app.exec()




