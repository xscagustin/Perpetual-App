import sys

from sqlalchemy.orm import Session

from PySide6.QtGui import QColor
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QLabel, QHeaderView, 
                               QMainWindow, QWidget, QTabWidget, 
                               QTableWidget, QTableWidgetItem, QVBoxLayout,
                               QPushButton, QAbstractItemView, QLineEdit,
                               QComboBox, QSpinBox, QFormLayout,
                               QSizePolicy, QButtonGroup, QHBoxLayout,
                               QGridLayout)
from listclasses2 import Base
from list_repo import add_item, get_items, delete_item, edit_item, get_columns



class ReadingList (QWidget):
      def __init__(self, parent:QWidget, session: Session, table : Base):
            super().__init__(parent)

            self.session = session
            self.table = table

            # Set the Table for startup
            rows = 30
            columns = get_columns(self.table)
            self.table_object = QTableWidget(rows ,len(columns))
            self.table_object.setSelectionBehavior(QAbstractItemView.SelectRows)
            self.table_object.setHorizontalHeaderLabels(columns)
            self.table_object.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

            self.table_object.cellClicked.connect(self.select_row)

            self.display_table()

            # Initialize the Input Widgets

            self.name_line = QLineEdit()
            self.author_line = QLineEdit()
            self.cpage_line = QSpinBox()
            self.cpage_line.setRange(1, 9999)
            self.tpage_line = QSpinBox()
            self.tpage_line.setRange(1, 9999)
            self.filetype_line = QComboBox()
            self.filetype_line.addItems(["PDF", "EPUB", "Physical"])
            self.status_line = QComboBox()
            self.status_line.addItems(["Not Started", "In Progress", "Done" ])

            # Organize the Input Widgets into a Form Layout (Two Columnar Organization so labels can be added)

            form = QFormLayout()
            clear_button = QPushButton(text='Clear', parent=self) # Button to Clear Input Widgets
            form.addRow("Book Name", self.name_line)
            form.addRow("Author Name", self.author_line)
            form.addRow("Current Page", self.cpage_line)
            form.addRow("Total Pages", self.tpage_line)
            form.addRow("File Type", self.filetype_line)
            form.addRow("Status", self.status_line)
            form.addWidget(clear_button)

            # Add Buttons for Add, Edit, Delete Functionality
            add_button = QPushButton(text='Add',parent=self)
            edit_button = QPushButton(text='Edit',parent=self)
            delete_button = QPushButton(text='Delete',parent=self)
            add_button.clicked.connect(self.add_entry)
            edit_button.clicked.connect(self.edit_entry)
            delete_button.clicked.connect(self.delete_entry)
            clear_button.clicked.connect(self.clear_inputs)

            # Group Button Groups
            func_buttons_layout = QVBoxLayout()
            func_buttons_layout.addWidget(add_button)
            func_buttons_layout.addWidget(edit_button)
            func_buttons_layout.addWidget(delete_button)

            # Group Input and Buttons Together
            
            inputs_layout = QVBoxLayout()
            inputs_layout.addLayout(form)
            inputs_layout.addLayout(func_buttons_layout)

            # Group Table and Input Widgets Together

            main_layout = QGridLayout()
            main_layout.addWidget(self.table_object, 0, 0, 3, 1)
            main_layout.addLayout(inputs_layout, 0, 2, 3, 2)
     

            self.setLayout(main_layout)

      def clear_inputs(self):
            self.name_line.clear()
            self.author_line.clear()
            self.cpage_line.setValue(0)
            self.tpage_line.setValue(0)
            self.filetype_line.setCurrentIndex(0)
            self.status_line.setCurrentIndex(0)


      def select_row(self):
            row_items = self.table_object.selectedItems()
            self.name_line.setText(row_items[0].text())
            self.author_line.setText(row_items[1].text())
            self.cpage_line.setValue(int(row_items[2].text()))
            self.tpage_line.setValue(int(row_items[3].text()))
            self.filetype_line.setCurrentText(row_items[4].text())
            self.status_line.setCurrentText(row_items[5].text())


      def display_table(self):
            books = get_items(self.session, self.table)
            print(books)
      
            for i, book in enumerate(books):
       
                  for j, data in enumerate(book):
   
                        if isinstance(data, int):
                              data = str(data)
                        book_data = QTableWidgetItem(data)
                        self.table_object.setItem(i, j, book_data)

                          
      def add_entry(self):

            name_value = self.name_line.text()
            author_value = self.author_line.text()
            cpage_value = self.cpage_line.value()
            tpage_value = self.tpage_line.value()
            filetype_value = self.filetype_line.currentText()
            status_value = self.status_line.currentText()

            add_item(self.session, self.table, 
                     name=name_value, author=author_value, current_page=cpage_value, 
                     total_pages=tpage_value, file_type=filetype_value, status=status_value)
          
            # items = get_items(self.session, self.table)
      
            self.display_table()

            #Clear Values
            self.name_line.clear()
            self.author_line.clear()
            self.cpage_line.clear()
            self.tpage_line.clear()
            self.filetype_line.setCurrentIndex(0)
            self.status_line.setCurrentIndex(0)
             
      def edit_entry(self):
            name_value = self.name_line.text()
            author_value = self.author_line.text()
            cpage_value = self.cpage_line.value()
            tpage_value = self.tpage_line.value()
            filetype_value = self.filetype_line.currentText()
            status_value = self.status_line.currentText()

            edit_item(self.session, self.table, name_value, 'name', author=author_value, 
                      current_page=cpage_value, total_pages=tpage_value, file_type=filetype_value, status=status_value)
            # get_items(self.session, self.table)
            self.display_table()

      def delete_entry(self):

            name_value = self.name_line.text()
             
            delete_item(self.session, self.table, name_value, 'name')
            # get_items(self.session, self.table)
            self.table_object.clearContents()
            self.display_table()
             
            
