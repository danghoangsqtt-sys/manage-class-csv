import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import pandas as pd
import os
from datetime import datetime
from db_manager import DatabaseManager

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class MilitaryPersonnelApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Hệ Thống Quản Lý Cán Bộ Quân Đội")
        self.geometry("1400x800")
        
        self.db = DatabaseManager()
        
        self.tabview = ctk.CTkTabview(self, width=1380, height=780)
        self.tabview.pack(pady=10, padx=10, fill="both", expand=True)
        
        self.tabview.add("Tổng Quan")
        self.tabview.add("Đơn Vị")
        self.tabview.add("Danh Sách Cán Bộ")
        
        self.setup_dashboard()
        self.setup_unit_management()
        self.setup_personnel_management()
        
        self.refresh_dashboard()
    
    def setup_dashboard(self):
        dashboard_frame = self.tabview.tab("Tổng Quan")
        
        title_label = ctk.CTkLabel(dashboard_frame, text="BẢNG TỔNG QUAN", 
                                   font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=20)
        
        stats_frame = ctk.CTkFrame(dashboard_frame)
        stats_frame.pack(pady=20, padx=40, fill="both", expand=True)
        
        self.stat_cards = {}
        stat_configs = [
            ("total_personnel", "Tổng Số Cán Bộ", "#1f77b4"),
            ("total_units", "Tổng Số Đơn Vị", "#ff7f0e"),
            ("party_members", "Đảng Viên", "#2ca02c"),
            ("minorities", "Dân Tộc Thiểu Số", "#d62728")
        ]
        
        for i, (key, label, color) in enumerate(stat_configs):
            card_frame = ctk.CTkFrame(stats_frame, fg_color=color, corner_radius=10)
            card_frame.grid(row=0, column=i, padx=20, pady=20, sticky="nsew")
            
            label_widget = ctk.CTkLabel(card_frame, text=label, 
                                       font=ctk.CTkFont(size=16, weight="bold"),
                                       text_color="white")
            label_widget.pack(pady=(20, 10))
            
            value_widget = ctk.CTkLabel(card_frame, text="0", 
                                       font=ctk.CTkFont(size=36, weight="bold"),
                                       text_color="white")
            value_widget.pack(pady=(10, 20))
            
            self.stat_cards[key] = value_widget
            stats_frame.grid_columnconfigure(i, weight=1)
    
    def refresh_dashboard(self):
        stats = self.db.get_statistics()
        self.stat_cards['total_personnel'].configure(text=str(stats['total_personnel']))
        self.stat_cards['total_units'].configure(text=str(stats['total_units']))
        self.stat_cards['party_members'].configure(text=str(stats['party_members']))
        self.stat_cards['minorities'].configure(text=str(stats['minorities']))
    
    def setup_unit_management(self):
        unit_frame = self.tabview.tab("Đơn Vị")
        
        title_label = ctk.CTkLabel(unit_frame, text="QUẢN LÝ ĐỔN VỊ", 
                                   font=ctk.CTkFont(size=20, weight="bold"))
        title_label.pack(pady=10)
        
        button_frame = ctk.CTkFrame(unit_frame)
        button_frame.pack(pady=10, fill="x", padx=20)
        
        ctk.CTkButton(button_frame, text="Thêm Đơn Vị Mới", 
                     command=self.add_unit_dialog).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Sửa Đơn Vị", 
                     command=self.edit_unit_dialog).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Xóa Đơn Vị", 
                     command=self.delete_unit).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Làm Mới", 
                     command=self.refresh_units).pack(side="left", padx=5)
        
        list_frame = ctk.CTkFrame(unit_frame)
        list_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("ID", "Tên Đơn Vị", "Mô Tả", "Số Cán Bộ")
        self.unit_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.unit_tree.heading(col, text=col)
            self.unit_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.unit_tree.yview)
        self.unit_tree.configure(yscrollcommand=scrollbar.set)
        
        self.unit_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.refresh_units()
    
    def refresh_units(self):
        for item in self.unit_tree.get_children():
            self.unit_tree.delete(item)
        
        units = self.db.get_all_units()
        for unit in units:
            unit_id, unit_name, description = unit
            count = self.db.get_unit_statistics(unit_id)
            self.unit_tree.insert("", "end", values=(unit_id, unit_name, description, count))
        
        self.refresh_dashboard()
    
    def add_unit_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Thêm Đơn Vị Mới")
        dialog.geometry("400x250")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Tên Đơn Vị:").pack(pady=(20, 5))
        name_entry = ctk.CTkEntry(dialog, width=300)
        name_entry.pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Mô Tả:").pack(pady=(10, 5))
        desc_entry = ctk.CTkEntry(dialog, width=300)
        desc_entry.pack(pady=5)
        
        def save_unit():
            name = name_entry.get().strip()
            desc = desc_entry.get().strip()
            
            if not name:
                messagebox.showerror("Lỗi", "Vui lòng nhập tên đơn vị!")
                return
            
            result = self.db.add_unit(name, desc)
            if result:
                messagebox.showinfo("Thành Công", "Đã thêm đơn vị mới!")
                self.refresh_units()
                dialog.destroy()
            else:
                messagebox.showerror("Lỗi", "Tên đơn vị đã tồn tại!")
        
        ctk.CTkButton(dialog, text="Lưu", command=save_unit).pack(pady=20)
    
    def edit_unit_dialog(self):
        selection = self.unit_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn đơn vị cần sửa!")
            return
        
        item = self.unit_tree.item(selection[0])
        unit_id, unit_name, description, _ = item['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Sửa Đơn Vị")
        dialog.geometry("400x250")
        dialog.grab_set()
        
        ctk.CTkLabel(dialog, text="Tên Đơn Vị:").pack(pady=(20, 5))
        name_entry = ctk.CTkEntry(dialog, width=300)
        name_entry.insert(0, unit_name)
        name_entry.pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Mô Tả:").pack(pady=(10, 5))
        desc_entry = ctk.CTkEntry(dialog, width=300)
        desc_entry.insert(0, description if description else "")
        desc_entry.pack(pady=5)
        
        def save_unit():
            name = name_entry.get().strip()
            desc = desc_entry.get().strip()
            
            if not name:
                messagebox.showerror("Lỗi", "Vui lòng nhập tên đơn vị!")
                return
            
            result = self.db.update_unit(unit_id, name, desc)
            if result:
                messagebox.showinfo("Thành Công", "Đã cập nhật đơn vị!")
                self.refresh_units()
                dialog.destroy()
            else:
                messagebox.showerror("Lỗi", "Tên đơn vị đã tồn tại!")
        
        ctk.CTkButton(dialog, text="Lưu", command=save_unit).pack(pady=20)
    
    def delete_unit(self):
        selection = self.unit_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn đơn vị cần xóa!")
            return
        
        item = self.unit_tree.item(selection[0])
        unit_id = item['values'][0]
        
        confirm = messagebox.askyesno("Xác Nhận", 
                                     "Bạn có chắc muốn xóa đơn vị này? Tất cả cán bộ trong đơn vị cũng sẽ bị xóa!")
        if confirm:
            self.db.delete_unit(unit_id)
            messagebox.showinfo("Thành Công", "Đã xóa đơn vị!")
            self.refresh_units()
            self.refresh_personnel_list()
    
    def setup_personnel_management(self):
        personnel_frame = self.tabview.tab("Danh Sách Cán Bộ")
        
        title_label = ctk.CTkLabel(personnel_frame, text="QUẢN LÝ CÁN BỘ", 
                                   font=ctk.CTkFont(size=20, weight="bold"))
        title_label.pack(pady=10)
        
        button_frame = ctk.CTkFrame(personnel_frame)
        button_frame.pack(pady=5, fill="x", padx=20)
        
        ctk.CTkButton(button_frame, text="Thêm Cán Bộ", 
                     command=self.add_personnel_dialog).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Sửa", 
                     command=self.edit_personnel_dialog).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Xóa", 
                     command=self.delete_personnel).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Xem Chi Tiết", 
                     command=self.view_personnel_detail).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Nhập CSV", 
                     command=self.import_csv).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Xuất Excel", 
                     command=self.export_excel).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="Xuất CSV", 
                     command=self.export_csv).pack(side="left", padx=5)
        
        search_frame = ctk.CTkFrame(personnel_frame)
        search_frame.pack(pady=5, fill="x", padx=20)
        
        ctk.CTkLabel(search_frame, text="Tìm Kiếm:").pack(side="left", padx=5)
        self.search_entry = ctk.CTkEntry(search_frame, width=200)
        self.search_entry.pack(side="left", padx=5)
        ctk.CTkButton(search_frame, text="Tìm", 
                     command=self.search_personnel).pack(side="left", padx=5)
        ctk.CTkButton(search_frame, text="Làm Mới", 
                     command=self.refresh_personnel_list).pack(side="left", padx=5)
        
        filter_frame = ctk.CTkFrame(personnel_frame)
        filter_frame.pack(pady=5, fill="x", padx=20)
        
        ctk.CTkLabel(filter_frame, text="Lọc:").pack(side="left", padx=5)
        
        ctk.CTkLabel(filter_frame, text="Dân Tộc:").pack(side="left", padx=(10, 2))
        self.ethnicity_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Kinh", "Tày", "Thái", "Mông", "Khác"],
                                               width=100)
        self.ethnicity_filter.set("Tất Cả")
        self.ethnicity_filter.pack(side="left", padx=2)
        
        ctk.CTkLabel(filter_frame, text="Tôn Giáo:").pack(side="left", padx=(10, 2))
        self.religion_filter = ctk.CTkComboBox(filter_frame, 
                                              values=["Tất Cả", "Không", "Đảng Viên", "Phật Giáo", "Công Giáo", "Khác"],
                                              width=100)
        self.religion_filter.set("Tất Cả")
        self.religion_filter.pack(side="left", padx=2)
        
        ctk.CTkLabel(filter_frame, text="Học Vấn:").pack(side="left", padx=(10, 2))
        self.education_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ", "Tiến Sĩ"],
                                               width=100)
        self.education_filter.set("Tất Cả")
        self.education_filter.pack(side="left", padx=2)
        
        ctk.CTkLabel(filter_frame, text="Tình Trạng:").pack(side="left", padx=(10, 2))
        self.financial_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Bình Thường", "Khó Khăn"],
                                               width=100)
        self.financial_filter.set("Tất Cả")
        self.financial_filter.pack(side="left", padx=2)
        
        ctk.CTkButton(filter_frame, text="Áp Dụng Lọc", 
                     command=self.apply_filters).pack(side="left", padx=10)
        
        list_frame = ctk.CTkFrame(personnel_frame)
        list_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("ID", "Họ Tên", "Cấp Bậc", "Đơn Vị", "Ngày Sinh", "Dân Tộc", 
                  "Tôn Giáo", "Học Vấn", "Tình Trạng")
        self.personnel_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        column_widths = [50, 150, 100, 120, 100, 80, 100, 100, 100]
        for col, width in zip(columns, column_widths):
            self.personnel_tree.heading(col, text=col)
            self.personnel_tree.column(col, width=width)
        
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.personnel_tree.yview)
        self.personnel_tree.configure(yscrollcommand=scrollbar.set)
        
        self.personnel_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.refresh_personnel_list()
    
    def refresh_personnel_list(self):
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.get_all_personnel()
        for person in personnel:
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank, unit_name, dob, ethnicity, religion, education, financial
            ))
        
        self.refresh_dashboard()
    
    def search_personnel(self):
        search_term = self.search_entry.get().strip()
        if not search_term:
            self.refresh_personnel_list()
            return
        
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.search_personnel(search_term)
        for person in personnel:
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank, unit_name, dob, ethnicity, religion, education, financial
            ))
    
    def apply_filters(self):
        ethnicity = None if self.ethnicity_filter.get() == "Tất Cả" else self.ethnicity_filter.get()
        religion = None if self.religion_filter.get() == "Tất Cả" else self.religion_filter.get()
        education = None if self.education_filter.get() == "Tất Cả" else self.education_filter.get()
        financial = None if self.financial_filter.get() == "Tất Cả" else self.financial_filter.get()
        
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.filter_personnel(ethnicity, religion, education, financial)
        for person in personnel:
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank, unit_name, dob, ethnicity, religion, education, financial
            ))
    
    def add_personnel_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Thêm Cán Bộ Mới")
        dialog.geometry("500x700")
        dialog.grab_set()
        
        form_frame = ctk.CTkScrollableFrame(dialog, width=460, height=650)
        form_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        units = self.db.get_all_units()
        unit_names = [unit[1] for unit in units]
        
        fields = {}
        
        ctk.CTkLabel(form_frame, text="Đơn Vị:").pack(pady=(10, 5))
        fields['unit'] = ctk.CTkComboBox(form_frame, values=unit_names, width=400)
        if unit_names:
            fields['unit'].set(unit_names[0])
        fields['unit'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Họ Tên:").pack(pady=(10, 5))
        fields['name'] = ctk.CTkEntry(form_frame, width=400)
        fields['name'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Cấp Bậc:").pack(pady=(10, 5))
        fields['rank'] = ctk.CTkComboBox(form_frame, 
                                        values=["Binh Nhất", "Binh Nhì", "Hạ Sĩ", "Trung Sĩ", "Thượng Sĩ", 
                                               "Thiếu Úy", "Trung Úy", "Thượng Úy", "Đại Úy", "Thiếu Tá", 
                                               "Trung Tá", "Thượng Tá", "Đại Tá"],
                                        width=400)
        fields['rank'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Ngày Sinh (YYYY-MM-DD):").pack(pady=(10, 5))
        fields['dob'] = ctk.CTkEntry(form_frame, width=400)
        fields['dob'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Dân Tộc:").pack(pady=(10, 5))
        fields['ethnicity'] = ctk.CTkComboBox(form_frame, 
                                             values=["Kinh", "Tày", "Thái", "Mông", "Khmer", "Hoa", "Nùng", "Khác"],
                                             width=400)
        fields['ethnicity'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Tôn Giáo:").pack(pady=(10, 5))
        fields['religion'] = ctk.CTkComboBox(form_frame, 
                                            values=["Không", "Đảng Viên", "Phật Giáo", "Công Giáo", "Tin Lành", "Khác"],
                                            width=400)
        fields['religion'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Học Vấn:").pack(pady=(10, 5))
        fields['education'] = ctk.CTkComboBox(form_frame, 
                                             values=["Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ", "Tiến Sĩ"],
                                             width=400)
        fields['education'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Tình Trạng Tài Chính:").pack(pady=(10, 5))
        fields['financial'] = ctk.CTkComboBox(form_frame, 
                                             values=["Bình Thường", "Khó Khăn"],
                                             width=400)
        fields['financial'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Ngày Nhập Ngũ (YYYY-MM-DD):").pack(pady=(10, 5))
        fields['join_date'] = ctk.CTkEntry(form_frame, width=400)
        fields['join_date'].insert(0, datetime.now().strftime("%Y-%m-%d"))
        fields['join_date'].pack(pady=5)
        
        fields['image_path'] = ""
        
        def select_image():
            file_path = filedialog.askopenfilename(
                title="Chọn Ảnh",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
            )
            if file_path:
                fields['image_path'] = file_path
                image_label.configure(text=f"Đã chọn: {os.path.basename(file_path)}")
        
        ctk.CTkButton(form_frame, text="Chọn Ảnh", command=select_image).pack(pady=10)
        image_label = ctk.CTkLabel(form_frame, text="Chưa chọn ảnh")
        image_label.pack(pady=5)
        
        def save_personnel():
            unit_name = fields['unit'].get()
            unit = self.db.get_unit_by_name(unit_name)
            if not unit:
                messagebox.showerror("Lỗi", "Đơn vị không tồn tại!")
                return
            
            unit_id = unit[0]
            name = fields['name'].get().strip()
            
            if not name:
                messagebox.showerror("Lỗi", "Vui lòng nhập họ tên!")
                return
            
            self.db.add_personnel(
                unit_id, name, fields['rank'].get(), fields['dob'].get(),
                fields['ethnicity'].get(), fields['religion'].get(),
                fields['education'].get(), fields['financial'].get(),
                fields['image_path'], fields['join_date'].get()
            )
            
            messagebox.showinfo("Thành Công", "Đã thêm cán bộ mới!")
            self.refresh_personnel_list()
            dialog.destroy()
        
        ctk.CTkButton(form_frame, text="Lưu", command=save_personnel).pack(pady=20)
    
    def edit_personnel_dialog(self):
        selection = self.personnel_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn cán bộ cần sửa!")
            return
        
        item = self.personnel_tree.item(selection[0])
        p_id = item['values'][0]
        
        personnel = self.db.get_all_personnel()
        person_data = None
        for person in personnel:
            if person[0] == p_id:
                person_data = person
                break
        
        if not person_data:
            return
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Sửa Thông Tin Cán Bộ")
        dialog.geometry("500x700")
        dialog.grab_set()
        
        form_frame = ctk.CTkScrollableFrame(dialog, width=460, height=650)
        form_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        units = self.db.get_all_units()
        unit_names = [unit[1] for unit in units]
        
        fields = {}
        
        ctk.CTkLabel(form_frame, text="Đơn Vị:").pack(pady=(10, 5))
        fields['unit'] = ctk.CTkComboBox(form_frame, values=unit_names, width=400)
        fields['unit'].set(person_data[11])
        fields['unit'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Họ Tên:").pack(pady=(10, 5))
        fields['name'] = ctk.CTkEntry(form_frame, width=400)
        fields['name'].insert(0, person_data[2])
        fields['name'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Cấp Bậc:").pack(pady=(10, 5))
        fields['rank'] = ctk.CTkComboBox(form_frame, 
                                        values=["Binh Nhất", "Binh Nhì", "Hạ Sĩ", "Trung Sĩ", "Thượng Sĩ", 
                                               "Thiếu Úy", "Trung Úy", "Thượng Úy", "Đại Úy", "Thiếu Tá", 
                                               "Trung Tá", "Thượng Tá", "Đại Tá"],
                                        width=400)
        fields['rank'].set(person_data[3])
        fields['rank'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Ngày Sinh (YYYY-MM-DD):").pack(pady=(10, 5))
        fields['dob'] = ctk.CTkEntry(form_frame, width=400)
        fields['dob'].insert(0, person_data[4])
        fields['dob'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Dân Tộc:").pack(pady=(10, 5))
        fields['ethnicity'] = ctk.CTkComboBox(form_frame, 
                                             values=["Kinh", "Tày", "Thái", "Mông", "Khmer", "Hoa", "Nùng", "Khác"],
                                             width=400)
        fields['ethnicity'].set(person_data[5])
        fields['ethnicity'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Tôn Giáo:").pack(pady=(10, 5))
        fields['religion'] = ctk.CTkComboBox(form_frame, 
                                            values=["Không", "Đảng Viên", "Phật Giáo", "Công Giáo", "Tin Lành", "Khác"],
                                            width=400)
        fields['religion'].set(person_data[6])
        fields['religion'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Học Vấn:").pack(pady=(10, 5))
        fields['education'] = ctk.CTkComboBox(form_frame, 
                                             values=["Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ", "Tiến Sĩ"],
                                             width=400)
        fields['education'].set(person_data[7])
        fields['education'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Tình Trạng Tài Chính:").pack(pady=(10, 5))
        fields['financial'] = ctk.CTkComboBox(form_frame, 
                                             values=["Bình Thường", "Khó Khăn"],
                                             width=400)
        fields['financial'].set(person_data[8])
        fields['financial'].pack(pady=5)
        
        ctk.CTkLabel(form_frame, text="Ngày Nhập Ngũ (YYYY-MM-DD):").pack(pady=(10, 5))
        fields['join_date'] = ctk.CTkEntry(form_frame, width=400)
        fields['join_date'].insert(0, person_data[10])
        fields['join_date'].pack(pady=5)
        
        fields['image_path'] = person_data[9]
        
        def select_image():
            file_path = filedialog.askopenfilename(
                title="Chọn Ảnh",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
            )
            if file_path:
                fields['image_path'] = file_path
                image_label.configure(text=f"Đã chọn: {os.path.basename(file_path)}")
        
        ctk.CTkButton(form_frame, text="Chọn Ảnh Mới", command=select_image).pack(pady=10)
        current_image = os.path.basename(fields['image_path']) if fields['image_path'] else "Chưa có ảnh"
        image_label = ctk.CTkLabel(form_frame, text=f"Ảnh hiện tại: {current_image}")
        image_label.pack(pady=5)
        
        def save_personnel():
            unit_name = fields['unit'].get()
            unit = self.db.get_unit_by_name(unit_name)
            if not unit:
                messagebox.showerror("Lỗi", "Đơn vị không tồn tại!")
                return
            
            unit_id = unit[0]
            name = fields['name'].get().strip()
            
            if not name:
                messagebox.showerror("Lỗi", "Vui lòng nhập họ tên!")
                return
            
            self.db.update_personnel(
                p_id, unit_id, name, fields['rank'].get(), fields['dob'].get(),
                fields['ethnicity'].get(), fields['religion'].get(),
                fields['education'].get(), fields['financial'].get(),
                fields['image_path'], fields['join_date'].get()
            )
            
            messagebox.showinfo("Thành Công", "Đã cập nhật thông tin!")
            self.refresh_personnel_list()
            dialog.destroy()
        
        ctk.CTkButton(form_frame, text="Lưu", command=save_personnel).pack(pady=20)
    
    def delete_personnel(self):
        selection = self.personnel_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn cán bộ cần xóa!")
            return
        
        item = self.personnel_tree.item(selection[0])
        p_id = item['values'][0]
        
        confirm = messagebox.askyesno("Xác Nhận", "Bạn có chắc muốn xóa cán bộ này?")
        if confirm:
            self.db.delete_personnel(p_id)
            messagebox.showinfo("Thành Công", "Đã xóa cán bộ!")
            self.refresh_personnel_list()
    
    def view_personnel_detail(self):
        selection = self.personnel_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn cán bộ để xem chi tiết!")
            return
        
        item = self.personnel_tree.item(selection[0])
        p_id = item['values'][0]
        
        personnel = self.db.get_all_personnel()
        person_data = None
        for person in personnel:
            if person[0] == p_id:
                person_data = person
                break
        
        if not person_data:
            return
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Thông Tin Chi Tiết")
        dialog.geometry("600x700")
        dialog.grab_set()
        
        main_frame = ctk.CTkScrollableFrame(dialog, width=560, height=660)
        main_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        if person_data[9] and os.path.exists(person_data[9]):
            try:
                img = Image.open(person_data[9])
                img = img.resize((200, 200), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = ctk.CTkLabel(main_frame, image=photo, text="")
                img_label.image = photo
                img_label.pack(pady=10)
            except:
                ctk.CTkLabel(main_frame, text="[Không thể tải ảnh]", 
                           font=ctk.CTkFont(size=14)).pack(pady=10)
        else:
            ctk.CTkLabel(main_frame, text="[Chưa có ảnh]", 
                       font=ctk.CTkFont(size=14)).pack(pady=10)
        
        info_text = f"""
ID: {person_data[0]}
Họ Tên: {person_data[2]}
Cấp Bậc: {person_data[3]}
Đơn Vị: {person_data[11]}
Ngày Sinh: {person_data[4]}
Dân Tộc: {person_data[5]}
Tôn Giáo: {person_data[6]}
Học Vấn: {person_data[7]}
Tình Trạng Tài Chính: {person_data[8]}
Ngày Nhập Ngũ: {person_data[10]}
        """
        
        ctk.CTkLabel(main_frame, text=info_text, 
                    font=ctk.CTkFont(size=14), 
                    justify="left").pack(pady=20)
        
        ctk.CTkButton(dialog, text="Đóng", command=dialog.destroy).pack(pady=10)
    
    def import_csv(self):
        file_path = filedialog.askopenfilename(
            title="Chọn File CSV",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if not file_path:
            return
        
        try:
            df = pd.read_csv(file_path, encoding='utf-8-sig')
            
            required_columns = ['unit_name', 'full_name', 'rank']
            for col in required_columns:
                if col not in df.columns:
                    messagebox.showerror("Lỗi", f"File CSV thiếu cột bắt buộc: {col}")
                    return
            
            imported = 0
            for _, row in df.iterrows():
                unit_name = str(row.get('unit_name', '')).strip()
                
                if not unit_name:
                    continue
                
                unit = self.db.get_unit_by_name(unit_name)
                if not unit:
                    unit_id = self.db.add_unit(unit_name, "")
                else:
                    unit_id = unit[0]
                
                full_name = str(row.get('full_name', '')).strip()
                if not full_name:
                    continue
                
                rank = str(row.get('rank', '')).strip()
                dob = str(row.get('date_of_birth', '')).strip()
                ethnicity = str(row.get('ethnicity', 'Kinh')).strip()
                religion = str(row.get('religion', 'Không')).strip()
                education = str(row.get('education_level', 'Trung Học')).strip()
                financial = str(row.get('financial_status', 'Bình Thường')).strip()
                image_path = str(row.get('image_path', '')).strip()
                join_date = str(row.get('join_date', datetime.now().strftime("%Y-%m-%d"))).strip()
                
                self.db.add_personnel(unit_id, full_name, rank, dob, ethnicity, 
                                    religion, education, financial, image_path, join_date)
                imported += 1
            
            messagebox.showinfo("Thành Công", f"Đã nhập {imported} cán bộ từ CSV!")
            self.refresh_personnel_list()
            self.refresh_units()
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể nhập CSV: {str(e)}")
    
    def export_excel(self):
        file_path = filedialog.asksaveasfilename(
            title="Lưu File Excel",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")]
        )
        
        if not file_path:
            return
        
        try:
            personnel = []
            for item in self.personnel_tree.get_children():
                values = self.personnel_tree.item(item)['values']
                personnel.append(values)
            
            df = pd.DataFrame(personnel, columns=[
                "ID", "Họ Tên", "Cấp Bậc", "Đơn Vị", "Ngày Sinh", 
                "Dân Tộc", "Tôn Giáo", "Học Vấn", "Tình Trạng"
            ])
            
            df.to_excel(file_path, index=False, engine='openpyxl')
            messagebox.showinfo("Thành Công", f"Đã xuất dữ liệu ra Excel: {file_path}")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất Excel: {str(e)}")
    
    def export_csv(self):
        file_path = filedialog.asksaveasfilename(
            title="Lưu File CSV",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if not file_path:
            return
        
        try:
            personnel = []
            for item in self.personnel_tree.get_children():
                values = self.personnel_tree.item(item)['values']
                personnel.append(values)
            
            df = pd.DataFrame(personnel, columns=[
                "ID", "Họ Tên", "Cấp Bậc", "Đơn Vị", "Ngày Sinh", 
                "Dân Tộc", "Tôn Giáo", "Học Vấn", "Tình Trạng"
            ])
            
            df.to_csv(file_path, index=False, encoding='utf-8-sig')
            messagebox.showinfo("Thành Công", f"Đã xuất dữ liệu ra CSV: {file_path}")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất CSV: {str(e)}")

if __name__ == "__main__":
    app = MilitaryPersonnelApp()
    app.mainloop()
