import os
import sys
import zipfile
import tempfile
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QFileDialog, QTextEdit, QMessageBox,
    QProgressBar, QGroupBox, QListWidget, QListWidgetItem, QSplitter
)
from PyQt5.QtGui import QPixmap, QFont, QLinearGradient, QBrush, QColor, QPalette
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer

class FileEmbedder(QThread):
    progress_updated = pyqtSignal(int)
    status_message = pyqtSignal(str)
    completed = pyqtSignal(str)
    error_occurred = pyqtSignal(str)

    def __init__(self, image_path, files_to_hide, output_path):
        super().__init__()
        self.image_path = image_path
        self.files_to_hide = files_to_hide  # 支持文件路径列表或文件夹路径
        self.output_path = output_path
        self.cancelled = False

    def run(self):
        try:
            # 验证文件
            self.status_message.emit("正在验证文件...")
            if not os.path.exists(self.image_path):
                raise FileNotFoundError(f"图片文件不存在: {self.image_path}")
            
            if not self.files_to_hide:
                raise ValueError("没有选择要隐藏的文件或文件夹")
            
            # 创建临时ZIP文件
            self.status_message.emit("正在创建临时压缩文件...")
            self.progress_updated.emit(10)
            
            with tempfile.NamedTemporaryFile(delete=False, suffix='.zip') as temp_zip_file:
                temp_zip_path = temp_zip_file.name
                
                # 将所有要隐藏的文件/文件夹添加到临时ZIP
                with zipfile.ZipFile(temp_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                    for item in self.files_to_hide:
                        if os.path.isfile(item):
                            # 添加文件
                            zipf.write(item, os.path.basename(item))
                            self.status_message.emit(f"已添加文件: {os.path.basename(item)}")
                        elif os.path.isdir(item):
                            # 添加文件夹
                            for root, dirs, files in os.walk(item):
                                for file in files:
                                    file_path = os.path.join(root, file)
                                    arcname = os.path.relpath(file_path, os.path.dirname(item))
                                    zipf.write(file_path, arcname)
                                    self.status_message.emit(f"已添加文件: {arcname}")
            
            # 获取文件大小
            image_size = os.path.getsize(self.image_path)
            zip_size = os.path.getsize(temp_zip_path)
            self.status_message.emit(f"图片大小: {image_size/1024:.2f} KB")
            self.status_message.emit(f"隐藏数据大小: {zip_size/1024:.2f} KB")
            
            # 读取图片数据
            self.status_message.emit("正在读取图片数据...")
            with open(self.image_path, 'rb') as img_file:
                image_data = img_file.read()
            
            self.progress_updated.emit(30)
            
            # 读取临时ZIP数据
            self.status_message.emit("正在读取隐藏数据...")
            with open(temp_zip_path, 'rb') as zip_file:
                zip_data = zip_file.read()
            
            self.progress_updated.emit(50)
            
            # 创建输出文件 - 合并图片和ZIP数据
            self.status_message.emit("正在合并数据...")
            with open(self.output_path, 'wb') as output_file:
                # 先写入图片数据
                output_file.write(image_data)
                # 再写入ZIP数据
                output_file.write(zip_data)
            
            self.progress_updated.emit(80)
            
            # 清理临时文件
            try:
                os.remove(temp_zip_path)
            except:
                self.status_message.emit("警告: 临时文件清理失败")
            
            self.progress_updated.emit(100)
            self.completed.emit(f"成功创建双重格式文件:\n{self.output_path}")
            
        except Exception as e:
            self.error_occurred.emit(f"处理错误: {str(e)}")

class NeonSteganographyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("隐写工具")
        self.setGeometry(100, 100, 1000, 800)
        self.init_ui()
        self.image_path = ""
        self.files_to_hide = []
        self.output_path = ""
        
        self.gradient_colors = [
            QColor(255, 0, 255),    # 紫色
            QColor(0, 255, 255),    # 青色
            QColor(255, 255, 0),    # 黄色
            QColor(255, 0, 0),      # 红色
            QColor(0, 0, 255)       # 蓝色
        ]
        self.current_color_index = 0
        self.gradient_timer = QTimer(self)
        self.gradient_timer.timeout.connect(self.update_gradient)
        self.gradient_timer.start(1000)  # 每1秒更新一次渐变
        
        self.update_gradient()

    def update_gradient(self):
        # 创建渐变
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        color1 = self.gradient_colors[self.current_color_index]
        color2 = self.gradient_colors[(self.current_color_index + 1) % len(self.gradient_colors)]
        gradient.setColorAt(0, color1)
        gradient.setColorAt(1, color2)
        
        # 更新窗口背景
        palette = self.palette()
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.setPalette(palette)
        
        # 更新标题颜色
        self.title_label.setStyleSheet(f"color: {color1.name()}; margin: 20px 0; font-size: 28px; font-weight: bold;")
        
        # 移动到下一组颜色
        self.current_color_index = (self.current_color_index + 1) % len(self.gradient_colors)

    def resizeEvent(self, event):
        # 窗口大小改变时更新渐变
        self.update_gradient()
        super().resizeEvent(event)
        
    def init_ui(self):
        # 主部件和布局
        main_widget = QWidget(self)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # 标题
        self.title_label = QLabel("图片隐写工具")
        self.title_label.setFont(QFont("Arial", 24, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.title_label)
        
        # 预览和文件列表分割器
        splitter = QSplitter(Qt.Horizontal)
        
        # 预览区域
        preview_group = QGroupBox("图片预览")
        self.style_group_box(preview_group)
        preview_layout = QVBoxLayout(preview_group)
        self.preview_label = QLabel()
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setMinimumHeight(300)
        self.preview_label.setStyleSheet("""
            background-color: rgba(0, 0, 0, 0.7);
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 10px;
            padding: 15px;
            color: white;
        """)
        self.preview_label.setText("选择图片后将在这里显示预览")
        preview_layout.addWidget(self.preview_label)
        splitter.addWidget(preview_group)
        
        # 隐藏文件列表
        files_group = QGroupBox("要隐藏的文件/文件夹")
        self.style_group_box(files_group)
        files_layout = QVBoxLayout(files_group)
        
        self.files_list = QListWidget()
        self.files_list.setStyleSheet("""
            background-color: rgba(0, 0, 0, 0.7);
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 10px;
            color: white;
            padding: 5px;
        """)
        files_layout.addWidget(self.files_list)
        
        # 添加文件按钮
        add_files_btn = QPushButton("添加文件...")
        add_files_btn.setStyleSheet(self.get_neon_button_style())
        add_files_btn.clicked.connect(self.add_files)
        
        # 添加文件夹按钮
        add_folder_btn = QPushButton("添加文件夹...")
        add_folder_btn.setStyleSheet(self.get_neon_button_style())
        add_folder_btn.clicked.connect(self.add_folder)
        
        # 移除选中项按钮
        remove_btn = QPushButton("移除选中项")
        remove_btn.setStyleSheet("""
            background-color: rgba(255, 0, 0, 0.3);
            color: white;
            border: 2px solid rgba(255, 0, 0, 0.7);
            border-radius: 8px;
            padding: 6px 12px;
            font-weight: bold;
        """)
        remove_btn.clicked.connect(self.remove_selected)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(add_files_btn)
        btn_layout.addWidget(add_folder_btn)
        btn_layout.addWidget(remove_btn)
        files_layout.addLayout(btn_layout)
        
        splitter.addWidget(files_group)
        splitter.setSizes([500, 500])  # 设置初始大小比例
        main_layout.addWidget(splitter)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid rgba(255, 255, 255, 0.5);
                border-radius: 8px;
                height: 25px;
                text-align: center;
                font-weight: bold;
                color: white;
                background-color: rgba(0, 0, 0, 0.5);
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                          stop:0 rgba(255,0,255,0.8),
                                          stop:0.5 rgba(0,255,255,0.8),
                                          stop:1 rgba(255,255,0,0.8));
                border-radius: 6px;
            }
        """)
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)
        
        # 文件选择区域
        file_group = QGroupBox("图片文件选择")
        self.style_group_box(file_group)
        file_layout = QHBoxLayout(file_group)
        
        img_label = QLabel("图片文件:")
        img_label.setStyleSheet("font-weight: bold; color: white; min-width: 80px;")
        self.img_path_label = QLabel("未选择")
        self.img_path_label.setStyleSheet("color: #ffffff;")
        self.select_img_btn = QPushButton("选择图片...")
        self.select_img_btn.setStyleSheet(self.get_neon_button_style())
        self.select_img_btn.clicked.connect(self.select_image)
        
        file_layout.addWidget(img_label)
        file_layout.addWidget(self.img_path_label, 1)
        file_layout.addWidget(self.select_img_btn)
        main_layout.addWidget(file_group)
        
        # 处理按钮
        self.process_btn = QPushButton("创建隐藏文件")
        self.process_btn.setStyleSheet("""
            background-color: rgba(0, 255, 0, 0.3);
            color: white;
            border: 2px solid rgba(0, 255, 0, 0.7);
            border-radius: 8px;
            padding: 12px 24px;
            font-size: 16px;
            font-weight: bold;
        """)
        self.process_btn.clicked.connect(self.process_files)
        self.process_btn.setEnabled(False)
        main_layout.addWidget(self.process_btn)
        
        # 状态信息
        status_group = QGroupBox("处理信息")
        self.style_group_box(status_group)
        status_layout = QVBoxLayout(status_group)
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setStyleSheet("""
            background-color: rgba(0, 0, 0, 0.7);
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 8px;
            padding: 10px;
            font-family: monospace;
            color: #00ff00;
        """)
        self.status_text.append("=== 图片隐写工具 ===")
        self.status_text.append("请选择一张图片和要隐藏的文件/文件夹")
        status_layout.addWidget(self.status_text)
        main_layout.addWidget(status_group)
        
        # 使用指南
        guide_group = QGroupBox("使用说明")
        self.style_group_box(guide_group)
        guide_layout = QVBoxLayout(guide_group)
        guide_label = QLabel("""
        <div style="color: white; line-height: 1.6;">
            <h3 style="color: #ff00ff;">使用步骤：</h3>
            <ol>
                <li>选择一张图片（支持JPG/PNG等常见格式）</li>
                <li>添加要隐藏的文件或文件夹（可添加多个）</li>
                <li>点击"创建隐藏文件"按钮</li>
                <li>生成的图片可以正常打开查看</li>
                <li>需要提取时，将文件后缀名改为.zip即可解压，直接看到隐藏的文件</li>
            </ol>
            
            <h3 style="color: #00ffff;">技术特点：</h3>
            <ul>
                <li>双重文件格式：既是合法图片又是合法ZIP</li>
                <li>支持隐藏多个文件和文件夹</li>
                <li>生成的图片保持原始外观</li>
                <li>100%兼容：图片和隐藏文件均不会损坏</li>
            </ul>
            
            <p style="font-weight: bold; color: #ff0000;">
                注意：请勿使用此工具隐藏非法内容！
            </p>
        </div>
        """)
        guide_label.setWordWrap(True)
        guide_layout.addWidget(guide_label)
        main_layout.addWidget(guide_group)
        
        self.setCentralWidget(main_widget)
        
        # 状态栏
        self.status_bar = self.statusBar()
        self.status_bar.setStyleSheet("color: white; background-color: rgba(0, 0, 0, 0.5);")
        self.status_bar.showMessage("就绪")

    def style_group_box(self, group_box):
        group_box.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                font-size: 14px;
                border: 2px solid rgba(255, 255, 255, 0.3);
                border-radius: 10px;
                margin-top: 1.5ex;
                padding: 10px;
                background-color: rgba(0, 0, 0, 0.5);
                color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 5px;
                color: #ffffff;
            }
        """)

    def get_neon_button_style(self):
        return """
            background-color: rgba(100, 100, 255, 0.3);
            color: white;
            border: 2px solid rgba(100, 100, 255, 0.7);
            border-radius: 8px;
            padding: 6px 12px;
            font-weight: bold;
        """
    
    def select_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择图片", "", 
            "图片文件 (*.jpg *.jpeg *.png *.bmp *.gif *.tiff)"
        )
        if file_path:
            self.image_path = file_path
            self.img_path_label.setText(os.path.basename(file_path))
            self.img_path_label.setStyleSheet("color: #00ff00; font-weight: bold;")
            
            # 显示图片预览
            pixmap = QPixmap(file_path)
            if not pixmap.isNull():
                # 缩放图片以适应预览区域
                scaled_pixmap = pixmap.scaled(
                    self.preview_label.width(), 
                    self.preview_label.height(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
                self.preview_label.setPixmap(scaled_pixmap)
                self.status_text.append(f"已选择图片: {os.path.basename(file_path)}")
                self.check_ready()
    
    def add_files(self):
        file_paths, _ = QFileDialog.getOpenFileNames(
            self, "选择要隐藏的文件", "", 
            "所有文件 (*)"
        )
        if file_paths:
            for path in file_paths:
                if path not in self.files_to_hide:
                    self.files_to_hide.append(path)
                    item = QListWidgetItem(os.path.basename(path))
                    item.setToolTip(path)
                    self.files_list.addItem(item)
            self.status_text.append(f"已添加 {len(file_paths)} 个文件")
            self.check_ready()
    
    def add_folder(self):
        folder_path = QFileDialog.getExistingDirectory(
            self, "选择要隐藏的文件夹", ""
        )
        if folder_path:
            if folder_path not in self.files_to_hide:
                self.files_to_hide.append(folder_path)
                item = QListWidgetItem(os.path.basename(folder_path) + "/")
                item.setToolTip(folder_path)
                self.files_list.addItem(item)
                self.status_text.append(f"已添加文件夹: {os.path.basename(folder_path)}")
                self.check_ready()
    
    def remove_selected(self):
        selected_items = self.files_list.selectedItems()
        if not selected_items:
            return
            
        for item in selected_items:
            index = self.files_list.row(item)
            self.files_list.takeItem(index)
            del self.files_to_hide[index]
        
        self.status_text.append(f"已移除 {len(selected_items)} 项")
        self.check_ready()
    
    def check_ready(self):
        if self.image_path and self.files_to_hide:
            self.process_btn.setEnabled(True)
            self.status_bar.showMessage(f"已准备好: 1张图片, {len(self.files_to_hide)}个隐藏项")
        else:
            self.process_btn.setEnabled(False)
            if self.image_path:
                self.status_bar.showMessage(f"请添加要隐藏的文件或文件夹")
            elif self.files_to_hide:
                self.status_bar.showMessage(f"请选择一张图片")
            else:
                self.status_bar.showMessage("请选择图片和要隐藏的文件")
    
    def process_files(self):
        # 设置输出路径
        default_dir = os.path.join(os.path.expanduser("~"), "NeonStegOutput")
        if not os.path.exists(default_dir):
            os.makedirs(default_dir)
            
        img_name = os.path.basename(self.image_path)
        img_base, img_ext = os.path.splitext(img_name)
        suggested_path = os.path.join(default_dir, f"{img_base}_secret{img_ext}")
        
        output_path, _ = QFileDialog.getSaveFileName(
            self, "保存生成的文件", suggested_path,
            f"图片文件 (*{img_ext})"
        )
        
        if not output_path:
            return
            
        self.output_path = output_path
        
        # 检查文件是否已存在
        if os.path.exists(self.output_path):
            reply = QMessageBox.question(
                self, "文件已存在",
                f"文件 {os.path.basename(self.output_path)} 已存在，要覆盖吗？",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.No:
                return
        
        # 初始化进度条
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_text.append("开始处理文件...")
        self.process_btn.setEnabled(False)
        self.status_bar.showMessage("处理中...")
        
        # 启动处理线程
        self.worker = FileEmbedder(
            self.image_path,
            self.files_to_hide,
            self.output_path
        )
        self.worker.progress_updated.connect(self.update_progress)
        self.worker.status_message.connect(self.status_text.append)
        self.worker.completed.connect(self.process_completed)
        self.worker.error_occurred.connect(self.show_error)
        self.worker.start()
    
    def update_progress(self, value):
        self.progress_bar.setValue(value)
    
    def process_completed(self, message):
        self.progress_bar.setValue(100)
        self.status_text.append(message)
        self.status_text.append("操作成功完成！")
        self.status_bar.showMessage("操作成功")
        
        # 显示成功信息
        QMessageBox.information(
            self, 
            "操作成功", 
            f"<b style='color:#00ff00'>文件已成功创建！</b><br><br>"
            f"图片查看：保持为图片格式 ({os.path.basename(self.output_path)})<br>"
            f"解压隐藏文件：将文件后缀名改为 .zip 后解压<br><br>"
            f"保存位置: {self.output_path}",
            QMessageBox.Ok
        )
        
        # 重置UI，但保留选择的文件以便再次处理
        self.process_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
    
    def show_error(self, message):
        self.status_text.append(f"<font color='red'>错误: {message}</font>")
        self.status_bar.showMessage("操作失败")
        self.progress_bar.setVisible(False)
        self.process_btn.setEnabled(True)
        QMessageBox.critical(
            self, 
            "发生错误", 
            f"<b style='color:#ff0000'>{message}</b><br><br>请检查文件并重试",
            QMessageBox.Ok
        )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # 全局样式
    app.setStyleSheet("""
        QLabel {
            color: white;
        }
        QPushButton:hover {
            filter: brightness(1.3);
        }
        QMessageBox {
            background-color: rgba(0, 0, 0, 0.8);
            color: white;
        }
        QFileDialog {
            background-color: rgba(0, 0, 0, 0.8);
            color: white;
        }
    """)
    
    window = NeonSteganographyApp()
    window.show()
    sys.exit(app.exec_())
