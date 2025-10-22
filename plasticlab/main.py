"""
PlasticLab - The friendly 3D print manager!

This is the main application window where all the magic happens.
"""
import sys
import os
import subprocess
import platform
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
                             QDialog, QLabel, QLineEdit, QTextEdit, QComboBox,
                             QFileDialog, QMessageBox, QSpinBox, QHeaderView,
                             QTabWidget, QGroupBox, QFormLayout, QFrame)
from PyQt6.QtCore import Qt, QSize, QUrl
from PyQt6.QtGui import QIcon, QFont, QColor, QPalette, QDesktopServices, QCursor
from plasticlab.database import Database
import shutil
from pathlib import Path


class ClickableLinkItem(QTableWidgetItem):
    """A clickable link in the table - makes files and URLs easy to access!"""
    
    def __init__(self, text, link_type="none", link_data=""):
        super().__init__(text)
        self.link_type = link_type  # Can be "file", "url", or "none"
        self.link_data = link_data
        
        if link_type != "none":
            self.setForeground(QColor("#58a6ff"))  # Nice blue color that fits our dark theme
            self.setToolTip(f"Click to open: {link_data}")
            font = self.font()
            font.setUnderline(True)
            self.setFont(font)


def open_file_location(file_path):
    """Pop open your file manager to show where a file is stored."""
    if not os.path.exists(file_path):
        QMessageBox.warning(None, "File Not Found", f"The file does not exist:\n{file_path}")
        return
    
    system = platform.system()
    file_path = os.path.abspath(file_path)
    
    try:
        if system == "Windows":
            # Windows Explorer with the file highlighted
            subprocess.run(['explorer', '/select,', file_path])
        elif system == "Darwin":  # macOS
            subprocess.run(['open', '-R', file_path])
        else:  # Linux and friends
            # Just open the folder containing the file
            directory = os.path.dirname(file_path)
            subprocess.run(['xdg-open', directory])
    except Exception as e:
        QMessageBox.warning(None, "Error", f"Could not open file location:\n{str(e)}")


def open_url(url):
    """Open a web link in your default browser."""
    if not url:
        return
    
    # Add https:// if someone forgot it
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    if not QDesktopServices.openUrl(QUrl(url)):
        QMessageBox.warning(None, "Error", f"Could not open URL:\n{url}")


class AddEditPrintDialog(QDialog):
    """The dialog where you add new prints or edit existing ones."""
    
    def __init__(self, parent=None, print_id=None, db=None):
        super().__init__(parent)
        self.db = db
        self.print_id = print_id
        self.stl_file_path = ""
        
        self.setWindowTitle("Edit Print Project" if print_id else "Add New Print Project")
        self.setModal(True)
        self.resize(700, 600)
        
        # Dark theme styling
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e1e;
            }
            QLabel {
                color: #e0e0e0;
                font-size: 13px;
            }
            QLineEdit, QTextEdit, QSpinBox, QComboBox {
                padding: 8px;
                border: 2px solid #404040;
                border-radius: 6px;
                background-color: #2b2b2b;
                color: #e0e0e0;
                font-size: 13px;
            }
            QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QComboBox:focus {
                border: 2px solid #0d6efd;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #e0e0e0;
                margin-right: 5px;
            }
            QComboBox QAbstractItemView {
                background-color: #2b2b2b;
                color: #e0e0e0;
                selection-background-color: #0d6efd;
                border: 1px solid #404040;
            }
            QSpinBox::up-button, QSpinBox::down-button {
                background-color: #404040;
                border: none;
            }
            QSpinBox::up-arrow, QSpinBox::down-arrow {
                width: 7px;
                height: 7px;
            }
            QPushButton {
                padding: 10px 20px;
                border: none;
                border-radius: 6px;
                background-color: #0d6efd;
                color: white;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0b5ed7;
            }
            QPushButton:pressed {
                background-color: #0a58ca;
            }
            QPushButton#secondaryButton {
                background-color: #6c757d;
            }
            QPushButton#secondaryButton:hover {
                background-color: #5c636a;
            }
            QPushButton#dangerButton {
                background-color: #dc3545;
            }
            QPushButton#dangerButton:hover {
                background-color: #bb2d3b;
            }
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                color: #e0e0e0;
                border: 2px solid #404040;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 12px;
                background-color: #252526;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        self.setup_ui()
        
        if print_id:
            self.load_print_data()
    
    def setup_ui(self):
        """Set up the dialog UI."""
        layout = QVBoxLayout()
        
        # Form layout for input fields
        form_layout = QFormLayout()
        
        # Name
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter print project name")
        form_layout.addRow("Name*:", self.name_input)
        
        # Purpose
        self.purpose_input = QLineEdit()
        self.purpose_input.setPlaceholderText("What is this print for?")
        form_layout.addRow("Purpose:", self.purpose_input)
        
        # Quantity
        self.quantity_input = QSpinBox()
        self.quantity_input.setMinimum(1)
        self.quantity_input.setMaximum(999)
        self.quantity_input.setValue(1)
        form_layout.addRow("Quantity:", self.quantity_input)
        
        # Priority
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Low", "Normal", "High"])
        self.priority_combo.setCurrentText("Normal")
        form_layout.addRow("Priority:", self.priority_combo)
        
        # Status
        self.status_combo = QComboBox()
        self.status_combo.addItems(["To Print", "Printing", "Completed", "On Hold", "Cancelled"])
        form_layout.addRow("Status:", self.status_combo)
        
        layout.addLayout(form_layout)
        
        # STL File section
        stl_group = QGroupBox("STL File")
        stl_layout = QVBoxLayout()
        
        # File upload
        file_layout = QHBoxLayout()
        self.file_label = QLabel("No file selected")
        self.file_label.setWordWrap(True)
        file_layout.addWidget(self.file_label, 1)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.setObjectName("secondaryButton")
        browse_btn.clicked.connect(self.browse_file)
        file_layout.addWidget(browse_btn)
        
        clear_file_btn = QPushButton("Clear")
        clear_file_btn.setObjectName("dangerButton")
        clear_file_btn.clicked.connect(self.clear_file)
        file_layout.addWidget(clear_file_btn)
        
        stl_layout.addLayout(file_layout)
        
        # Link
        link_layout = QHBoxLayout()
        link_layout.addWidget(QLabel("Or Link:"))
        self.link_input = QLineEdit()
        self.link_input.setPlaceholderText("https://www.thingiverse.com/thing:...")
        link_layout.addWidget(self.link_input, 1)
        stl_layout.addLayout(link_layout)
        
        stl_group.setLayout(stl_layout)
        layout.addWidget(stl_group)
        
        # Notes
        notes_label = QLabel("Notes:")
        layout.addWidget(notes_label)
        
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("Add any additional notes here...")
        self.notes_input.setMaximumHeight(100)
        layout.addWidget(self.notes_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        save_btn = QPushButton("Save")
        save_btn.setDefault(True)
        save_btn.setMinimumWidth(100)
        save_btn.clicked.connect(self.save_print)
        button_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setObjectName("secondaryButton")
        cancel_btn.setMinimumWidth(100)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def browse_file(self):
        """Let the user pick an STL file from their computer."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select STL File",
            "",
            "STL Files (*.stl);;All Files (*)"
        )
        
        if file_path:
            self.stl_file_path = file_path
            self.file_label.setText(os.path.basename(file_path))
    
    def clear_file(self):
        """Remove the selected file (in case you picked the wrong one)."""
        self.stl_file_path = ""
        self.file_label.setText("No file selected")
    
    def load_print_data(self):
        """Fill in the form with data from an existing print (for editing)."""
        print_data = self.db.get_print_by_id(self.print_id)
        if print_data:
            self.name_input.setText(print_data['name'])
            self.purpose_input.setText(print_data['purpose'] or "")
            self.quantity_input.setValue(print_data['quantity'])
            self.priority_combo.setCurrentText(print_data['priority'])
            self.status_combo.setCurrentText(print_data['status'])
            self.link_input.setText(print_data['stl_link'] or "")
            self.notes_input.setPlainText(print_data['notes'] or "")
            
            if print_data['stl_file_path']:
                self.stl_file_path = print_data['stl_file_path']
                self.file_label.setText(os.path.basename(print_data['stl_file_path']))
    
    def save_print(self):
        """Save the print project to the database."""
        name = self.name_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "Validation Error", "Please enter a name for the print project.")
            return
        
        purpose = self.purpose_input.text().strip()
        link = self.link_input.text().strip()
        notes = self.notes_input.toPlainText().strip()
        status = self.status_combo.currentText()
        priority = self.priority_combo.currentText()
        quantity = self.quantity_input.value()
        
        # Handle STL file storage
        stored_file_path = ""
        if self.stl_file_path:
            # Create stl_files directory in user's home directory if it doesn't exist
            stl_dir = Path.home() / ".plasticlab" / "stl_files"
            stl_dir.mkdir(parents=True, exist_ok=True)
            
            # Copy file to storage directory with unique name
            file_name = os.path.basename(self.stl_file_path)
            if self.print_id:
                # If editing, use the print ID in the filename
                stored_file_path = str(stl_dir / f"{self.print_id}_{file_name}")
            else:
                # For new prints, we'll need to update this after getting the ID
                stored_file_path = str(stl_dir / file_name)
            
            # Only copy if it's a new file (not already in our storage)
            if not self.stl_file_path.startswith(str(stl_dir)):
                try:
                    shutil.copy2(self.stl_file_path, stored_file_path)
                except Exception as e:
                    QMessageBox.warning(self, "File Error", f"Could not copy STL file: {str(e)}")
                    return
            else:
                stored_file_path = self.stl_file_path
        
        try:
            if self.print_id:
                # Update existing print
                self.db.update_print(
                    self.print_id,
                    name=name,
                    purpose=purpose,
                    stl_file_path=stored_file_path,
                    stl_link=link,
                    notes=notes,
                    status=status,
                    priority=priority,
                    quantity=quantity
                )
            else:
                # Add new print
                new_id = self.db.add_print(
                    name=name,
                    purpose=purpose,
                    stl_file_path=stored_file_path,
                    stl_link=link,
                    notes=notes,
                    status=status,
                    priority=priority,
                    quantity=quantity
                )
                
                # If we stored a file, rename it with the proper ID
                if stored_file_path and not self.stl_file_path.startswith("stl_files"):
                    file_name = os.path.basename(self.stl_file_path)
                    new_path = str(Path("stl_files") / f"{new_id}_{file_name}")
                    try:
                        os.rename(stored_file_path, new_path)
                        self.db.update_print(new_id, stl_file_path=new_path)
                    except Exception as e:
                        print(f"Warning: Could not rename file: {e}")
            
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Could not save print: {str(e)}")


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.db = Database()
        
        self.setWindowTitle("PlasticLab - 3D Print Manager")
        self.setMinimumSize(1100, 700)
        
        # Dark theme color scheme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QWidget {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            }
            QPushButton {
                padding: 10px 20px;
                border: none;
                border-radius: 6px;
                background-color: #0d6efd;
                color: white;
                font-size: 13px;
                font-weight: bold;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #0b5ed7;
            }
            QPushButton:pressed {
                background-color: #0a58ca;
            }
            QPushButton#editButton {
                background-color: #198754;
            }
            QPushButton#editButton:hover {
                background-color: #157347;
            }
            QPushButton#deleteButton {
                background-color: #dc3545;
            }
            QPushButton#deleteButton:hover {
                background-color: #bb2d3b;
            }
            QPushButton#refreshButton {
                background-color: #6c757d;
            }
            QPushButton#refreshButton:hover {
                background-color: #5c636a;
            }
            QComboBox {
                padding: 8px 12px;
                border: 2px solid #404040;
                border-radius: 6px;
                background-color: #2b2b2b;
                color: #e0e0e0;
                font-size: 13px;
                min-width: 150px;
            }
            QComboBox:focus {
                border: 2px solid #0d6efd;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #e0e0e0;
                margin-right: 5px;
            }
            QComboBox QAbstractItemView {
                background-color: #2b2b2b;
                color: #e0e0e0;
                selection-background-color: #0d6efd;
                border: 1px solid #404040;
            }
            QTableWidget {
                background-color: #252526;
                border: 1px solid #404040;
                border-radius: 8px;
                gridline-color: #404040;
                color: #e0e0e0;
                font-size: 13px;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #333;
            }
            QTableWidget::item:selected {
                background-color: #094771;
                color: #ffffff;
            }
            QTableWidget::item:alternate {
                background-color: #2b2b2b;
            }
            QHeaderView::section {
                background-color: #1e1e1e;
                padding: 10px;
                border: none;
                border-bottom: 2px solid #404040;
                border-right: 1px solid #404040;
                font-weight: bold;
                font-size: 13px;
                color: #e0e0e0;
            }
            QStatusBar {
                background-color: #252526;
                border-top: 1px solid #404040;
                color: #b0b0b0;
                font-size: 13px;
                padding: 5px;
            }
        """)
        
        self.setup_ui()
        self.load_prints()
    
    def setup_ui(self):
        """Set up the main window UI."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout with margins
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        central_widget.setLayout(main_layout)
        
        # Header section
        header_widget = QFrame()
        header_widget.setStyleSheet("""
            QFrame {
                background-color: #252526;
                border: 1px solid #404040;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        header_layout = QVBoxLayout(header_widget)
        
        # Title
        title_label = QLabel("PlasticLab - 3D Print Management")
        title_font = QFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: #e0e0e0; background: transparent;")
        header_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Organize and track your 3D printing projects")
        subtitle_label.setStyleSheet("color: #b0b0b0; font-size: 14px; background: transparent;")
        header_layout.addWidget(subtitle_label)
        
        main_layout.addWidget(header_widget)
        
        # Toolbar with buttons
        toolbar_widget = QFrame()
        toolbar_widget.setStyleSheet("""
            QFrame {
                background-color: #252526;
                border: 1px solid #404040;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        toolbar_layout = QHBoxLayout(toolbar_widget)
        toolbar_layout.setSpacing(10)
        
        add_btn = QPushButton("Add Print")
        add_btn.setMinimumHeight(40)
        add_btn.clicked.connect(self.add_print)
        toolbar_layout.addWidget(add_btn)
        
        edit_btn = QPushButton("Edit")
        edit_btn.setObjectName("editButton")
        edit_btn.setMinimumHeight(40)
        edit_btn.clicked.connect(self.edit_print)
        toolbar_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Delete")
        delete_btn.setObjectName("deleteButton")
        delete_btn.setMinimumHeight(40)
        delete_btn.clicked.connect(self.delete_print)
        toolbar_layout.addWidget(delete_btn)
        
        # Spacer
        toolbar_layout.addSpacing(30)
        
        # Separator line
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.VLine)
        separator.setStyleSheet("background-color: #404040;")
        toolbar_layout.addWidget(separator)
        
        toolbar_layout.addSpacing(30)
        
        # Filter section
        filter_label = QLabel("Filter:")
        filter_label.setStyleSheet("color: #e0e0e0; font-weight: bold; font-size: 14px; background: transparent;")
        toolbar_layout.addWidget(filter_label)
        
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "To Print", "Printing", "Completed", "On Hold", "Cancelled"])
        self.filter_combo.setMinimumHeight(40)
        self.filter_combo.currentTextChanged.connect(self.load_prints)
        toolbar_layout.addWidget(self.filter_combo)
        
        toolbar_layout.addStretch()
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.setObjectName("refreshButton")
        refresh_btn.setMinimumHeight(40)
        refresh_btn.clicked.connect(self.load_prints)
        toolbar_layout.addWidget(refresh_btn)
        
        main_layout.addWidget(toolbar_widget)
        
        # Table container
        table_container = QFrame()
        table_container.setStyleSheet("""
            QFrame {
                background-color: #252526;
                border: 1px solid #404040;
                border-radius: 10px;
                padding: 5px;
            }
        """)
        table_layout = QVBoxLayout(table_container)
        table_layout.setContentsMargins(0, 0, 0, 0)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Purpose", "Quantity", "Priority", "Status", "STL", "Notes Preview"
        ])
        
        # Configure table
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(True)
        self.table.verticalHeader().setVisible(False)
        self.table.doubleClicked.connect(self.edit_print)
        self.table.cellClicked.connect(self.handle_cell_click)
        
        # Set column widths
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.ResizeMode.Stretch)
        
        # Set row height
        self.table.verticalHeader().setDefaultSectionSize(45)
        
        table_layout.addWidget(self.table)
        main_layout.addWidget(table_container)
        
        # Status bar with statistics
        self.update_statistics()
    
    def load_prints(self):
        """Load and display all print projects."""
        status_filter = self.filter_combo.currentText()
        prints = self.db.get_all_prints(status_filter)
        
        self.table.setRowCount(len(prints))
        
        for row, print_data in enumerate(prints):
            # ID
            id_item = QTableWidgetItem(str(print_data['id']))
            id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 0, id_item)
            
            # Name
            name_item = QTableWidgetItem(print_data['name'])
            name_font = QFont()
            name_font.setBold(True)
            name_item.setFont(name_font)
            self.table.setItem(row, 1, name_item)
            
            # Purpose
            self.table.setItem(row, 2, QTableWidgetItem(print_data['purpose'] or ""))
            
            # Quantity
            qty_item = QTableWidgetItem(str(print_data['quantity']))
            qty_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 3, qty_item)
            
            # Priority with modern colors
            priority_item = QTableWidgetItem(print_data['priority'])
            priority_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if print_data['priority'] == 'High':
                priority_item.setForeground(QColor("#f85149"))  # Bright red for dark theme
                priority_item.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            elif print_data['priority'] == 'Low':
                priority_item.setForeground(QColor("#8b949e"))  # Gray
            else:
                priority_item.setForeground(QColor("#58a6ff"))  # Light blue
            self.table.setItem(row, 4, priority_item)
            
            # Status with modern colors
            status_item = QTableWidgetItem(print_data['status'])
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if print_data['status'] == 'Completed':
                status_item.setForeground(QColor("#3fb950"))  # Green for dark theme
                status_item.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            elif print_data['status'] == 'Printing':
                status_item.setForeground(QColor("#58a6ff"))  # Light blue
                status_item.setFont(QFont("Arial", 12, QFont.Weight.Bold))
            elif print_data['status'] == 'On Hold':
                status_item.setForeground(QColor("#d29922"))  # Orange
            elif print_data['status'] == 'Cancelled':
                status_item.setForeground(QColor("#8b949e"))  # Gray
            self.table.setItem(row, 5, status_item)
            
            # STL with clickable links
            stl_parts = []
            link_type = "none"
            link_data = ""
            
            if print_data['stl_file_path'] and print_data['stl_link']:
                stl_parts.append("File")
                stl_parts.append("Link")
                link_type = "both"
                link_data = f"file:{print_data['stl_file_path']}|url:{print_data['stl_link']}"
            elif print_data['stl_file_path']:
                stl_parts.append("Open File")
                link_type = "file"
                link_data = print_data['stl_file_path']
            elif print_data['stl_link']:
                stl_parts.append("Open Link")
                link_type = "url"
                link_data = print_data['stl_link']
            
            stl_text = " | ".join(stl_parts) if stl_parts else "-"
            stl_item = ClickableLinkItem(stl_text, link_type, link_data)
            stl_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, 6, stl_item)
            
            # Notes preview (first 50 chars)
            notes = print_data['notes'] or ""
            notes_preview = notes[:50] + "..." if len(notes) > 50 else notes
            notes_item = QTableWidgetItem(notes_preview)
            notes_item.setForeground(QColor("#8b949e"))
            self.table.setItem(row, 7, notes_item)
        
        self.update_statistics()
    
    def handle_cell_click(self, row, column):
        """Handle clicks on table cells, especially for STL links."""
        # Column 6 is the STL column
        if column == 6:
            item = self.table.item(row, column)
            if isinstance(item, ClickableLinkItem) and item.link_type != "none":
                if item.link_type == "file":
                    open_file_location(item.link_data)
                elif item.link_type == "url":
                    open_url(item.link_data)
                elif item.link_type == "both":
                    # Show a dialog to choose
                    parts = item.link_data.split('|')
                    file_path = parts[0].replace('file:', '')
                    url = parts[1].replace('url:', '')
                    
                    msg = QMessageBox(self)
                    msg.setWindowTitle("Open STL")
                    msg.setText("This project has both a file and a link. What would you like to open?")
                    msg.setStyleSheet("""
                        QMessageBox {
                            background-color: #2b2b2b;
                            color: #e0e0e0;
                        }
                        QPushButton {
                            min-width: 100px;
                            padding: 8px;
                        }
                    """)
                    
                    file_btn = msg.addButton("Open File Location", QMessageBox.ButtonRole.ActionRole)
                    link_btn = msg.addButton("Open Link in Browser", QMessageBox.ButtonRole.ActionRole)
                    cancel_btn = msg.addButton("Cancel", QMessageBox.ButtonRole.RejectRole)
                    
                    msg.exec()
                    
                    if msg.clickedButton() == file_btn:
                        open_file_location(file_path)
                    elif msg.clickedButton() == link_btn:
                        open_url(url)
    
    def add_print(self):
        """Open dialog to add a new print project."""
        dialog = AddEditPrintDialog(self, db=self.db)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_prints()
    
    def edit_print(self):
        """Open dialog to edit the selected print project."""
        selected_rows = self.table.selectedIndexes()
        if not selected_rows:
            QMessageBox.information(self, "No Selection", "Please select a print project to edit.")
            return
        
        row = selected_rows[0].row()
        print_id = int(self.table.item(row, 0).text())
        
        dialog = AddEditPrintDialog(self, print_id=print_id, db=self.db)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.load_prints()
    
    def delete_print(self):
        """Delete the selected print project."""
        selected_rows = self.table.selectedIndexes()
        if not selected_rows:
            QMessageBox.information(self, "No Selection", "Please select a print project to delete.")
            return
        
        row = selected_rows[0].row()
        print_id = int(self.table.item(row, 0).text())
        print_name = self.table.item(row, 1).text()
        
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete '{print_name}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            # Get the file path before deleting from database
            print_data = self.db.get_print_by_id(print_id)
            file_path = print_data['stl_file_path'] if print_data else None
            
            # Delete from database
            self.db.delete_print(print_id)
            
            # Delete the STL file if it exists
            if file_path and os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except Exception as e:
                    print(f"Warning: Could not delete file: {e}")
            
            self.load_prints()
    
    def update_statistics(self):
        """Update the status bar with statistics."""
        stats = self.db.get_statistics()
        status_text = f"Total Projects: {stats['total']}"
        
        if 'by_status' in stats:
            status_counts = []
            for status, count in stats['by_status'].items():
                status_counts.append(f"{status}: {count}")
            if status_counts:
                status_text += "  |  " + ", ".join(status_counts)
        
        self.statusBar().showMessage(status_text)
    
    def closeEvent(self, event):
        """Handle window close event."""
        self.db.close()
        event.accept()


def main():
    """Main entry point for the application."""
    app = QApplication(sys.argv)
    
    # Set application metadata
    app.setApplicationName("PlasticLab")
    app.setOrganizationName("PlasticLab")
    app.setApplicationVersion("1.0.0")
    
    # Use Fusion style for better cross-platform appearance
    app.setStyle('Fusion')
    
    # Set a dark color palette
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor("#1e1e1e"))
    palette.setColor(QPalette.ColorRole.WindowText, QColor("#e0e0e0"))
    palette.setColor(QPalette.ColorRole.Base, QColor("#252526"))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#2b2b2b"))
    palette.setColor(QPalette.ColorRole.Text, QColor("#e0e0e0"))
    palette.setColor(QPalette.ColorRole.Button, QColor("#0d6efd"))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor("#ffffff"))
    palette.setColor(QPalette.ColorRole.Highlight, QColor("#0d6efd"))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#ffffff"))
    app.setPalette(palette)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
