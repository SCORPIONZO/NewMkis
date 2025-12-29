from PyQt6.QtWidgets import QDialog, QVBoxLayout, QGroupBox, QFormLayout, QLineEdit, QPushButton, QHBoxLayout
from PyQt6.QtCore import Qt
from config_manager import config_manager

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Camera Settings")
        self.setModal(True)
        self.resize(400, 300)
        
        # Apply dark theme stylesheet
        self.setStyleSheet("""
            QDialog {
                background-color: #2b2b2b;
                color: #ffffff;
                font-family: "Segoe UI", Arial, sans-serif;
            }
            
            QGroupBox {
                background-color: #3c3c3c;
                border: 1px solid #555555;
                border-radius: 6px;
                margin-top: 1ex;
                padding: 10px;
                font-weight: bold;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0px 5px 0px 5px;
                color: #ffffff;
            }
            
            QLineEdit {
                background-color: #3c3c3c;
                border: 1px solid #555555;
                padding: 5px;
                color: #ffffff;
            }
            
            QLineEdit:focus {
                border: 1px solid #777777;
            }
            
            QPushButton {
                background-color: #3c3c3c;
                border: 1px solid #555555;
                padding: 6px;
                min-width: 70px;
                color: #ffffff;
            }
            
            QPushButton:hover {
                background-color: #555555;
            }
            
            QPushButton:pressed {
                background-color: #666666;
            }
        """)
        
        self.setup_ui()
        self.load_settings()
    
    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Camera 1 settings
        cam1_group = QGroupBox("Camera 1")
        cam1_layout = QFormLayout()
        self.cam1_ip = QLineEdit()
        self.cam1_username = QLineEdit()
        self.cam1_password = QLineEdit()
        self.cam1_password.setEchoMode(QLineEdit.EchoMode.Password)
        cam1_layout.addRow("IP Address:", self.cam1_ip)
        cam1_layout.addRow("Username:", self.cam1_username)
        cam1_layout.addRow("Password:", self.cam1_password)
        cam1_group.setLayout(cam1_layout)
        layout.addWidget(cam1_group)
        
        # Camera 2 settings
        cam2_group = QGroupBox("Camera 2")
        cam2_layout = QFormLayout()
        self.cam2_ip = QLineEdit()
        self.cam2_username = QLineEdit()
        self.cam2_password = QLineEdit()
        self.cam2_password.setEchoMode(QLineEdit.EchoMode.Password)
        cam2_layout.addRow("IP Address:", self.cam2_ip)
        cam2_layout.addRow("Username:", self.cam2_username)
        cam2_layout.addRow("Password:", self.cam2_password)
        cam2_group.setLayout(cam2_layout)
        layout.addWidget(cam2_group)
        
        # Pan-Tilt settings
        pt_group = QGroupBox("Pan-Tilt Unit")
        pt_layout = QFormLayout()
        self.pt_ip = QLineEdit()
        pt_layout.addRow("IP Address:", self.pt_ip)
        pt_group.setLayout(pt_layout)
        layout.addWidget(pt_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.cancel_btn = QPushButton("Cancel")
        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.cancel_btn)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def load_settings(self):
        cam1_config = config_manager.get_camera_config("camera1")
        cam2_config = config_manager.get_camera_config("camera2")
        pt_config = config_manager.get_camera_config("pan_tilt")
        
        self.cam1_ip.setText(cam1_config.get("ip", ""))
        self.cam1_username.setText(cam1_config.get("username", ""))
        self.cam1_password.setText(cam1_config.get("password", ""))
        
        self.cam2_ip.setText(cam2_config.get("ip", ""))
        self.cam2_username.setText(cam2_config.get("username", ""))
        self.cam2_password.setText(cam2_config.get("password", ""))
        
        self.pt_ip.setText(pt_config.get("ip", ""))
    
    def save_settings(self):
        config = config_manager.config.copy()
        config["cameras"]["camera1"]["ip"] = self.cam1_ip.text()
        config["cameras"]["camera1"]["username"] = self.cam1_username.text()
        config["cameras"]["camera1"]["password"] = self.cam1_password.text()
        
        config["cameras"]["camera2"]["ip"] = self.cam2_ip.text()
        config["cameras"]["camera2"]["username"] = self.cam2_username.text()
        config["cameras"]["camera2"]["password"] = self.cam2_password.text()
        
        config["cameras"]["pan_tilt"]["ip"] = self.pt_ip.text()
        
        config_manager.save_config(config)
        return config