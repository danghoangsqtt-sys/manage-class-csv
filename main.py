import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog, Menu
from PIL import Image, ImageTk
import pandas as pd
import os
from datetime import datetime
from db_manager import DatabaseManager
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
matplotlib.use('TkAgg')

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("dark-blue")

COLORS = {
    'sidebar_bg': '#1a1a2e',
    'sidebar_hover': '#16213e',
    'sidebar_active': '#0f3460',
    'content_bg': '#f5f5f5',
    'card_blue': '#1e88e5',
    'card_orange': '#fb8c00',
    'card_green': '#43a047',
    'card_red': '#e53935',
    'primary': '#1976d2',
    'primary_hover': '#1565c0',
    'danger': '#d32f2f',
    'danger_hover': '#c62828',
    'success': '#388e3c',
    'text_dark': '#212121',
    'text_light': '#ffffff',
    'border': '#e0e0e0'
}

ICONS = {
    'dashboard': '📊',
    'units': '🏛️',
    'personnel': '👥',
    'settings': '⚙️',
    'add': '➕',
    'edit': '✏️',
    'delete': '🗑️',
    'view': '👁️',
    'import': '📥',
    'export': '📤',
    'search': '🔍',
    'filter': '🔧',
    'refresh': '🔄'
}

class MilitaryPersonnelApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Hệ Thống Quản Lý Cán Bộ Quân Đội")
        self.geometry("1500x900")
        self.minsize(1200, 700)
        
        self.db = DatabaseManager()
        self.current_page = "dashboard"
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        self.setup_sidebar()
        self.setup_main_content()
        
        self.show_dashboard()
    
    def setup_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLORS['sidebar_bg'])
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.pack(fill="x", pady=(20, 30))
        
        ctk.CTkLabel(logo_frame, text="⭐", font=ctk.CTkFont(size=32),
                    text_color=COLORS['text_light']).pack()
        ctk.CTkLabel(logo_frame, text="QUẢN LÝ QUÂN ĐỘI", 
                    font=ctk.CTkFont(size=14, weight="bold"),
                    text_color=COLORS['text_light']).pack(pady=(5, 0))
        
        nav_items = [
            ("dashboard", f"{ICONS['dashboard']}  Tổng Quan", self.show_dashboard),
            ("units", f"{ICONS['units']}  Đơn Vị", self.show_units),
            ("personnel", f"{ICONS['personnel']}  Cán Bộ", self.show_personnel),
        ]
        
        self.nav_buttons = {}
        for key, text, command in nav_items:
            btn = ctk.CTkButton(
                self.sidebar, text=text, anchor="w",
                font=ctk.CTkFont(size=14),
                fg_color="transparent", text_color=COLORS['text_light'],
                hover_color=COLORS['sidebar_hover'],
                height=45, corner_radius=8,
                command=lambda k=key, c=command: self.navigate(k, c)
            )
            btn.pack(fill="x", padx=15, pady=3)
            self.nav_buttons[key] = btn
        
        self.sidebar.pack_propagate(False)
        
        footer = ctk.CTkLabel(self.sidebar, text="v2.0 - Modern UI",
                             font=ctk.CTkFont(size=10),
                             text_color="#888888")
        footer.pack(side="bottom", pady=20)
    
    def navigate(self, key, command):
        for k, btn in self.nav_buttons.items():
            if k == key:
                btn.configure(fg_color=COLORS['sidebar_active'])
            else:
                btn.configure(fg_color="transparent")
        self.current_page = key
        command()
    
    def setup_main_content(self):
        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color=COLORS['content_bg'])
        self.main_container.grid(row=0, column=1, sticky="nsew")
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(1, weight=1)
        
        self.header = ctk.CTkFrame(self.main_container, height=60, fg_color="white", corner_radius=0)
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_propagate(False)
        
        self.header_title = ctk.CTkLabel(self.header, text="TỔNG QUAN",
                                        font=ctk.CTkFont(size=20, weight="bold"),
                                        text_color=COLORS['text_dark'])
        self.header_title.pack(side="left", padx=30, pady=15)
        
        self.content_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)
    
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        self.clear_content()
        self.header_title.configure(text="📊 TỔNG QUAN")
        self.nav_buttons["dashboard"].configure(fg_color=COLORS['sidebar_active'])
        
        stats = self.db.get_statistics()
        
        cards_frame = ctk.CTkFrame(self.content_frame, fg_color="transparent")
        cards_frame.pack(fill="x", pady=(0, 20))
        
        stat_configs = [
            ("Tổng Số Cán Bộ", stats['total_personnel'], COLORS['card_blue'], "👥"),
            ("Tổng Số Đơn Vị", stats['total_units'], COLORS['card_orange'], "🏛️"),
            ("Đảng Viên", stats['party_members'], COLORS['card_green'], "⭐"),
            ("Dân Tộc Thiểu Số", stats['minorities'], COLORS['card_red'], "🌍")
        ]
        
        for i, (label, value, color, icon) in enumerate(stat_configs):
            card = ctk.CTkFrame(cards_frame, fg_color=color, corner_radius=15, height=120)
            card.pack(side="left", fill="both", expand=True, padx=10)
            
            card_content = ctk.CTkFrame(card, fg_color="transparent")
            card_content.pack(expand=True, fill="both", padx=20, pady=15)
            
            ctk.CTkLabel(card_content, text=icon, font=ctk.CTkFont(size=28),
                        text_color="rgba(255,255,255,0.8)").pack(anchor="w")
            ctk.CTkLabel(card_content, text=str(value), 
                        font=ctk.CTkFont(size=36, weight="bold"),
                        text_color="white").pack(anchor="w")
            ctk.CTkLabel(card_content, text=label,
                        font=ctk.CTkFont(size=12),
                        text_color="rgba(255,255,255,0.9)").pack(anchor="w")
        
        charts_frame = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=15)
        charts_frame.pack(fill="both", expand=True, pady=10)
        
        self.create_charts(charts_frame)
    
    def create_charts(self, parent):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4), facecolor='white')
        fig.patch.set_facecolor('white')
        
        personnel = self.db.get_all_personnel()
        
        if personnel:
            ethnicity_counts = {}
            rank_counts = {}
            for person in personnel:
                eth = person[5] if person[5] else "Không rõ"
                rank = person[3] if person[3] else "Không rõ"
                ethnicity_counts[eth] = ethnicity_counts.get(eth, 0) + 1
                rank_counts[rank] = rank_counts.get(rank, 0) + 1
            
            if ethnicity_counts:
                colors_pie = ['#1e88e5', '#43a047', '#fb8c00', '#e53935', '#8e24aa', '#00acc1']
                labels = list(ethnicity_counts.keys())[:6]
                sizes = list(ethnicity_counts.values())[:6]
                ax1.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors_pie[:len(sizes)],
                       startangle=90, textprops={'fontsize': 9})
                ax1.set_title('Phân Bố Dân Tộc', fontsize=12, fontweight='bold', pad=10)
            else:
                ax1.text(0.5, 0.5, 'Chưa có dữ liệu', ha='center', va='center', fontsize=12)
                ax1.set_title('Phân Bố Dân Tộc', fontsize=12, fontweight='bold')
            
            if rank_counts:
                ranks = list(rank_counts.keys())[:8]
                counts = list(rank_counts.values())[:8]
                bars = ax2.barh(ranks, counts, color='#1976d2')
                ax2.set_xlabel('Số Lượng', fontsize=10)
                ax2.set_title('Thống Kê Cấp Bậc', fontsize=12, fontweight='bold', pad=10)
                ax2.tick_params(axis='y', labelsize=8)
                for bar, count in zip(bars, counts):
                    ax2.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                            str(count), va='center', fontsize=9)
            else:
                ax2.text(0.5, 0.5, 'Chưa có dữ liệu', ha='center', va='center', fontsize=12)
                ax2.set_title('Thống Kê Cấp Bậc', fontsize=12, fontweight='bold')
        else:
            ax1.text(0.5, 0.5, 'Chưa có dữ liệu', ha='center', va='center', fontsize=12)
            ax1.set_title('Phân Bố Dân Tộc', fontsize=12, fontweight='bold')
            ax2.text(0.5, 0.5, 'Chưa có dữ liệu', ha='center', va='center', fontsize=12)
            ax2.set_title('Thống Kê Cấp Bậc', fontsize=12, fontweight='bold')
        
        plt.tight_layout(pad=3)
        
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
    
    def show_units(self):
        self.clear_content()
        self.header_title.configure(text="🏛️ QUẢN LÝ ĐƠN VỊ")
        
        toolbar = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=10, height=60)
        toolbar.pack(fill="x", pady=(0, 15))
        toolbar.pack_propagate(False)
        
        btn_frame = ctk.CTkFrame(toolbar, fg_color="transparent")
        btn_frame.pack(side="left", padx=15, pady=10)
        
        ctk.CTkButton(btn_frame, text=f"{ICONS['add']} Thêm Mới", 
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, height=35,
                     command=self.add_unit_dialog).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text=f"{ICONS['edit']} Sửa",
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, height=35,
                     command=self.edit_unit_dialog).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text=f"{ICONS['delete']} Xóa",
                     fg_color=COLORS['danger'], hover_color=COLORS['danger_hover'],
                     corner_radius=8, height=35,
                     command=self.delete_unit).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text=f"{ICONS['refresh']} Làm Mới",
                     fg_color="#757575", hover_color="#616161",
                     corner_radius=8, height=35,
                     command=self.refresh_units).pack(side="left", padx=5)
        
        table_frame = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=10)
        table_frame.pack(fill="both", expand=True)
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview",
                       background="white",
                       foreground=COLORS['text_dark'],
                       fieldbackground="white",
                       rowheight=40,
                       font=('Segoe UI', 11))
        style.configure("Custom.Treeview.Heading",
                       background=COLORS['primary'],
                       foreground="white",
                       font=('Segoe UI', 11, 'bold'),
                       relief="flat")
        style.map("Custom.Treeview",
                 background=[('selected', COLORS['primary'])],
                 foreground=[('selected', 'white')])
        style.map("Custom.Treeview.Heading",
                 background=[('active', COLORS['primary_hover'])])
        
        columns = ("ID", "Tên Đơn Vị", "Mô Tả", "Số Cán Bộ")
        self.unit_tree = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                     style="Custom.Treeview", height=15)
        
        col_widths = [80, 250, 400, 120]
        for col, width in zip(columns, col_widths):
            self.unit_tree.heading(col, text=col)
            self.unit_tree.column(col, width=width, anchor="center")
        
        scrollbar = ctk.CTkScrollbar(table_frame, command=self.unit_tree.yview)
        self.unit_tree.configure(yscrollcommand=scrollbar.set)
        
        self.unit_tree.pack(side="left", fill="both", expand=True, padx=15, pady=15)
        scrollbar.pack(side="right", fill="y", pady=15, padx=(0, 15))
        
        self.unit_tree.bind("<Button-3>", self.show_unit_context_menu)
        
        self.unit_context_menu = Menu(self, tearoff=0)
        self.unit_context_menu.add_command(label="✏️ Sửa", command=self.edit_unit_dialog)
        self.unit_context_menu.add_command(label="🗑️ Xóa", command=self.delete_unit)
        self.unit_context_menu.add_separator()
        self.unit_context_menu.add_command(label="👁️ Xem Cán Bộ", command=self.view_unit_personnel)
        
        self.refresh_units()
    
    def show_unit_context_menu(self, event):
        item = self.unit_tree.identify_row(event.y)
        if item:
            self.unit_tree.selection_set(item)
            self.unit_context_menu.post(event.x_root, event.y_root)
    
    def view_unit_personnel(self):
        selection = self.unit_tree.selection()
        if selection:
            self.show_personnel()
    
    def refresh_units(self):
        for item in self.unit_tree.get_children():
            self.unit_tree.delete(item)
        
        units = self.db.get_all_units()
        for i, unit in enumerate(units):
            unit_id, unit_name, description = unit
            count = self.db.get_unit_statistics(unit_id)
            tag = 'oddrow' if i % 2 else 'evenrow'
            self.unit_tree.insert("", "end", values=(unit_id, unit_name, description or "", count), tags=(tag,))
        
        self.unit_tree.tag_configure('oddrow', background='#f5f5f5')
        self.unit_tree.tag_configure('evenrow', background='white')
    
    def show_personnel(self):
        self.clear_content()
        self.header_title.configure(text="👥 QUẢN LÝ CÁN BỘ")
        
        toolbar = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=10, height=60)
        toolbar.pack(fill="x", pady=(0, 10))
        toolbar.pack_propagate(False)
        
        btn_frame = ctk.CTkFrame(toolbar, fg_color="transparent")
        btn_frame.pack(side="left", padx=15, pady=10)
        
        ctk.CTkButton(btn_frame, text=f"{ICONS['add']} Thêm", 
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, height=35, width=100,
                     command=self.add_personnel_dialog).pack(side="left", padx=3)
        ctk.CTkButton(btn_frame, text=f"{ICONS['edit']} Sửa",
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, height=35, width=80,
                     command=self.edit_personnel_dialog).pack(side="left", padx=3)
        ctk.CTkButton(btn_frame, text=f"{ICONS['delete']} Xóa",
                     fg_color=COLORS['danger'], hover_color=COLORS['danger_hover'],
                     corner_radius=8, height=35, width=80,
                     command=self.delete_personnel).pack(side="left", padx=3)
        ctk.CTkButton(btn_frame, text=f"{ICONS['view']} Chi Tiết",
                     fg_color="#7b1fa2", hover_color="#6a1b9a",
                     corner_radius=8, height=35, width=100,
                     command=self.view_personnel_detail).pack(side="left", padx=3)
        
        io_frame = ctk.CTkFrame(toolbar, fg_color="transparent")
        io_frame.pack(side="right", padx=15, pady=10)
        
        ctk.CTkButton(io_frame, text=f"{ICONS['import']} Nhập CSV",
                     fg_color=COLORS['success'], hover_color="#2e7d32",
                     corner_radius=8, height=35,
                     command=self.import_csv).pack(side="left", padx=3)
        ctk.CTkButton(io_frame, text=f"{ICONS['export']} Excel",
                     fg_color="#ff5722", hover_color="#e64a19",
                     corner_radius=8, height=35,
                     command=self.export_excel).pack(side="left", padx=3)
        ctk.CTkButton(io_frame, text=f"{ICONS['export']} CSV",
                     fg_color="#795548", hover_color="#5d4037",
                     corner_radius=8, height=35,
                     command=self.export_csv).pack(side="left", padx=3)
        
        search_filter_frame = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=10, height=55)
        search_filter_frame.pack(fill="x", pady=(0, 10))
        search_filter_frame.pack_propagate(False)
        
        search_frame = ctk.CTkFrame(search_filter_frame, fg_color="transparent")
        search_frame.pack(side="left", padx=15, pady=10)
        
        ctk.CTkLabel(search_frame, text=f"{ICONS['search']}", font=ctk.CTkFont(size=16)).pack(side="left", padx=(0, 5))
        self.search_entry = ctk.CTkEntry(search_frame, width=200, placeholder_text="Tìm kiếm theo tên...")
        self.search_entry.pack(side="left", padx=5)
        self.search_entry.bind("<Return>", lambda e: self.search_personnel())
        ctk.CTkButton(search_frame, text="Tìm", width=60, height=30,
                     fg_color=COLORS['primary'], corner_radius=6,
                     command=self.search_personnel).pack(side="left", padx=5)
        ctk.CTkButton(search_frame, text=f"{ICONS['refresh']}", width=40, height=30,
                     fg_color="#757575", corner_radius=6,
                     command=self.refresh_personnel_list).pack(side="left", padx=5)
        
        filter_frame = ctk.CTkFrame(search_filter_frame, fg_color="transparent")
        filter_frame.pack(side="right", padx=15, pady=10)
        
        ctk.CTkLabel(filter_frame, text=f"{ICONS['filter']} Lọc:", 
                    font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        
        self.ethnicity_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Kinh", "Tày", "Thái", "Mông", "Khác"],
                                               width=90, height=30)
        self.ethnicity_filter.set("Tất Cả")
        self.ethnicity_filter.pack(side="left", padx=3)
        
        self.religion_filter = ctk.CTkComboBox(filter_frame, 
                                              values=["Tất Cả", "Không", "Đảng Viên", "Phật Giáo", "Công Giáo"],
                                              width=100, height=30)
        self.religion_filter.set("Tất Cả")
        self.religion_filter.pack(side="left", padx=3)
        
        self.education_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ"],
                                               width=100, height=30)
        self.education_filter.set("Tất Cả")
        self.education_filter.pack(side="left", padx=3)
        
        self.financial_filter = ctk.CTkComboBox(filter_frame, 
                                               values=["Tất Cả", "Bình Thường", "Khó Khăn"],
                                               width=100, height=30)
        self.financial_filter.set("Tất Cả")
        self.financial_filter.pack(side="left", padx=3)
        
        ctk.CTkButton(filter_frame, text="Áp Dụng", width=80, height=30,
                     fg_color=COLORS['primary'], corner_radius=6,
                     command=self.apply_filters).pack(side="left", padx=5)
        
        table_frame = ctk.CTkFrame(self.content_frame, fg_color="white", corner_radius=10)
        table_frame.pack(fill="both", expand=True)
        
        columns = ("ID", "Họ Tên", "Cấp Bậc", "Đơn Vị", "Ngày Sinh", "Dân Tộc", 
                  "Tôn Giáo", "Học Vấn", "Tình Trạng")
        self.personnel_tree = ttk.Treeview(table_frame, columns=columns, show="headings", 
                                          style="Custom.Treeview", height=18)
        
        col_widths = [50, 150, 90, 120, 90, 70, 90, 90, 90]
        for col, width in zip(columns, col_widths):
            self.personnel_tree.heading(col, text=col)
            self.personnel_tree.column(col, width=width, anchor="center")
        
        scrollbar = ctk.CTkScrollbar(table_frame, command=self.personnel_tree.yview)
        self.personnel_tree.configure(yscrollcommand=scrollbar.set)
        
        self.personnel_tree.pack(side="left", fill="both", expand=True, padx=15, pady=15)
        scrollbar.pack(side="right", fill="y", pady=15, padx=(0, 15))
        
        self.personnel_tree.bind("<Button-3>", self.show_personnel_context_menu)
        self.personnel_tree.bind("<Double-1>", lambda e: self.view_personnel_detail())
        
        self.personnel_context_menu = Menu(self, tearoff=0)
        self.personnel_context_menu.add_command(label="👁️ Xem Chi Tiết", command=self.view_personnel_detail)
        self.personnel_context_menu.add_command(label="✏️ Sửa", command=self.edit_personnel_dialog)
        self.personnel_context_menu.add_separator()
        self.personnel_context_menu.add_command(label="🗑️ Xóa", command=self.delete_personnel)
        
        self.refresh_personnel_list()
    
    def show_personnel_context_menu(self, event):
        item = self.personnel_tree.identify_row(event.y)
        if item:
            self.personnel_tree.selection_set(item)
            self.personnel_context_menu.post(event.x_root, event.y_root)
    
    def refresh_personnel_list(self):
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.get_all_personnel()
        for i, person in enumerate(personnel):
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            tag = 'oddrow' if i % 2 else 'evenrow'
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank or "", unit_name or "", dob or "", 
                ethnicity or "", religion or "", education or "", financial or ""
            ), tags=(tag,))
        
        self.personnel_tree.tag_configure('oddrow', background='#f5f5f5')
        self.personnel_tree.tag_configure('evenrow', background='white')
    
    def search_personnel(self):
        search_term = self.search_entry.get().strip()
        if not search_term:
            self.refresh_personnel_list()
            return
        
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.search_personnel(search_term)
        for i, person in enumerate(personnel):
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            tag = 'oddrow' if i % 2 else 'evenrow'
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank or "", unit_name or "", dob or "",
                ethnicity or "", religion or "", education or "", financial or ""
            ), tags=(tag,))
    
    def apply_filters(self):
        ethnicity = None if self.ethnicity_filter.get() == "Tất Cả" else self.ethnicity_filter.get()
        religion = None if self.religion_filter.get() == "Tất Cả" else self.religion_filter.get()
        education = None if self.education_filter.get() == "Tất Cả" else self.education_filter.get()
        financial = None if self.financial_filter.get() == "Tất Cả" else self.financial_filter.get()
        
        for item in self.personnel_tree.get_children():
            self.personnel_tree.delete(item)
        
        personnel = self.db.filter_personnel(ethnicity, religion, education, financial)
        for i, person in enumerate(personnel):
            p_id, unit_id, full_name, rank, dob, ethnicity, religion, education, financial, image_path, join_date, unit_name = person
            tag = 'oddrow' if i % 2 else 'evenrow'
            self.personnel_tree.insert("", "end", values=(
                p_id, full_name, rank or "", unit_name or "", dob or "",
                ethnicity or "", religion or "", education or "", financial or ""
            ), tags=(tag,))
    
    def add_unit_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Thêm Đơn Vị Mới")
        dialog.geometry("450x280")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.transient(self)
        
        main_frame = ctk.CTkFrame(dialog, fg_color="white", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(main_frame, text="➕ Thêm Đơn Vị Mới",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    text_color=COLORS['text_dark']).pack(pady=(20, 20))
        
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="x", padx=30)
        
        ctk.CTkLabel(form_frame, text="Tên Đơn Vị:", anchor="w",
                    font=ctk.CTkFont(size=12)).pack(fill="x", pady=(0, 5))
        name_entry = ctk.CTkEntry(form_frame, height=35, corner_radius=8)
        name_entry.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(form_frame, text="Mô Tả:", anchor="w",
                    font=ctk.CTkFont(size=12)).pack(fill="x", pady=(0, 5))
        desc_entry = ctk.CTkEntry(form_frame, height=35, corner_radius=8)
        desc_entry.pack(fill="x", pady=(0, 15))
        
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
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
        
        ctk.CTkButton(btn_frame, text="Lưu", width=100, height=35,
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, command=save_unit).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Hủy", width=100, height=35,
                     fg_color="#757575", hover_color="#616161",
                     corner_radius=8, command=dialog.destroy).pack(side="left", padx=10)
    
    def edit_unit_dialog(self):
        selection = self.unit_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn đơn vị cần sửa!")
            return
        
        item = self.unit_tree.item(selection[0])
        unit_id, unit_name, description, _ = item['values']
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Sửa Đơn Vị")
        dialog.geometry("450x280")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.transient(self)
        
        main_frame = ctk.CTkFrame(dialog, fg_color="white", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(main_frame, text="✏️ Sửa Đơn Vị",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    text_color=COLORS['text_dark']).pack(pady=(20, 20))
        
        form_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(fill="x", padx=30)
        
        ctk.CTkLabel(form_frame, text="Tên Đơn Vị:", anchor="w",
                    font=ctk.CTkFont(size=12)).pack(fill="x", pady=(0, 5))
        name_entry = ctk.CTkEntry(form_frame, height=35, corner_radius=8)
        name_entry.insert(0, unit_name)
        name_entry.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(form_frame, text="Mô Tả:", anchor="w",
                    font=ctk.CTkFont(size=12)).pack(fill="x", pady=(0, 5))
        desc_entry = ctk.CTkEntry(form_frame, height=35, corner_radius=8)
        desc_entry.insert(0, description if description else "")
        desc_entry.pack(fill="x", pady=(0, 15))
        
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(pady=20)
        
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
        
        ctk.CTkButton(btn_frame, text="Lưu", width=100, height=35,
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     corner_radius=8, command=save_unit).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Hủy", width=100, height=35,
                     fg_color="#757575", hover_color="#616161",
                     corner_radius=8, command=dialog.destroy).pack(side="left", padx=10)
    
    def delete_unit(self):
        selection = self.unit_tree.selection()
        if not selection:
            messagebox.showwarning("Cảnh Báo", "Vui lòng chọn đơn vị cần xóa!")
            return
        
        item = self.unit_tree.item(selection[0])
        unit_id = item['values'][0]
        
        confirm = messagebox.askyesno("Xác Nhận", 
                                     "Bạn có chắc muốn xóa đơn vị này?\nTất cả cán bộ trong đơn vị cũng sẽ bị xóa!")
        if confirm:
            self.db.delete_unit(unit_id)
            messagebox.showinfo("Thành Công", "Đã xóa đơn vị!")
            self.refresh_units()
    
    def add_personnel_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Thêm Cán Bộ Mới")
        dialog.geometry("650x700")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.transient(self)
        
        main_frame = ctk.CTkFrame(dialog, fg_color="white", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(main_frame, text="➕ Thêm Cán Bộ Mới",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    text_color=COLORS['text_dark']).pack(pady=(15, 10))
        
        scroll_frame = ctk.CTkScrollableFrame(main_frame, fg_color="transparent", height=550)
        scroll_frame.pack(fill="both", expand=True, padx=20)
        
        units = self.db.get_all_units()
        unit_names = [unit[1] for unit in units]
        
        fields = {}
        
        personal_frame = ctk.CTkFrame(scroll_frame, fg_color="#f8f9fa", corner_radius=10)
        personal_frame.pack(fill="x", pady=10, padx=5)
        ctk.CTkLabel(personal_frame, text="📋 Thông Tin Cá Nhân",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=15, pady=(10, 5))
        
        row1 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row1, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Họ Tên:", anchor="w").pack(fill="x")
        fields['name'] = ctk.CTkEntry(col1, height=32)
        fields['name'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row1, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Ngày Sinh:", anchor="w").pack(fill="x")
        fields['dob'] = ctk.CTkEntry(col2, height=32, placeholder_text="YYYY-MM-DD")
        fields['dob'].pack(fill="x", pady=(2, 0))
        
        row2 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row2, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Dân Tộc:", anchor="w").pack(fill="x")
        fields['ethnicity'] = ctk.CTkComboBox(col1, height=32,
                                             values=["Kinh", "Tày", "Thái", "Mông", "Khmer", "Hoa", "Nùng", "Khác"])
        fields['ethnicity'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row2, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Tôn Giáo:", anchor="w").pack(fill="x")
        fields['religion'] = ctk.CTkComboBox(col2, height=32,
                                            values=["Không", "Đảng Viên", "Phật Giáo", "Công Giáo", "Tin Lành", "Khác"])
        fields['religion'].pack(fill="x", pady=(2, 0))
        
        row3 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row3.pack(fill="x", padx=15, pady=(5, 15))
        
        col1 = ctk.CTkFrame(row3, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Học Vấn:", anchor="w").pack(fill="x")
        fields['education'] = ctk.CTkComboBox(col1, height=32,
                                             values=["Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ", "Tiến Sĩ"])
        fields['education'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row3, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Tình Trạng Tài Chính:", anchor="w").pack(fill="x")
        fields['financial'] = ctk.CTkComboBox(col2, height=32,
                                             values=["Bình Thường", "Khó Khăn"])
        fields['financial'].pack(fill="x", pady=(2, 0))
        
        service_frame = ctk.CTkFrame(scroll_frame, fg_color="#f8f9fa", corner_radius=10)
        service_frame.pack(fill="x", pady=10, padx=5)
        ctk.CTkLabel(service_frame, text="⭐ Thông Tin Công Tác",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=15, pady=(10, 5))
        
        row4 = ctk.CTkFrame(service_frame, fg_color="transparent")
        row4.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row4, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Đơn Vị:", anchor="w").pack(fill="x")
        fields['unit'] = ctk.CTkComboBox(col1, height=32, values=unit_names if unit_names else [""])
        if unit_names:
            fields['unit'].set(unit_names[0])
        fields['unit'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row4, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Cấp Bậc:", anchor="w").pack(fill="x")
        fields['rank'] = ctk.CTkComboBox(col2, height=32,
                                        values=["Binh Nhất", "Binh Nhì", "Hạ Sĩ", "Trung Sĩ", "Thượng Sĩ", 
                                               "Thiếu Úy", "Trung Úy", "Thượng Úy", "Đại Úy", "Thiếu Tá", 
                                               "Trung Tá", "Thượng Tá", "Đại Tá"])
        fields['rank'].pack(fill="x", pady=(2, 0))
        
        row5 = ctk.CTkFrame(service_frame, fg_color="transparent")
        row5.pack(fill="x", padx=15, pady=(5, 15))
        
        col1 = ctk.CTkFrame(row5, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Ngày Nhập Ngũ:", anchor="w").pack(fill="x")
        fields['join_date'] = ctk.CTkEntry(col1, height=32)
        fields['join_date'].insert(0, datetime.now().strftime("%Y-%m-%d"))
        fields['join_date'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row5, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        
        fields['image_path'] = ""
        
        def select_image():
            file_path = filedialog.askopenfilename(
                title="Chọn Ảnh",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
            )
            if file_path:
                fields['image_path'] = file_path
                image_btn.configure(text=f"📷 {os.path.basename(file_path)[:20]}...")
        
        image_btn = ctk.CTkButton(col2, text="📷 Chọn Ảnh", height=32,
                                 fg_color="#9e9e9e", hover_color="#757575",
                                 command=select_image)
        ctk.CTkLabel(col2, text="Ảnh Hồ Sơ:", anchor="w").pack(fill="x")
        image_btn.pack(fill="x", pady=(2, 0))
        
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(pady=15)
        
        def save_personnel():
            unit_name = fields['unit'].get()
            unit = self.db.get_unit_by_name(unit_name)
            if not unit:
                messagebox.showerror("Lỗi", "Vui lòng chọn đơn vị!")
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
        
        ctk.CTkButton(btn_frame, text="💾 Lưu", width=120, height=40,
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     font=ctk.CTkFont(size=13, weight="bold"),
                     corner_radius=8, command=save_personnel).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="❌ Hủy", width=120, height=40,
                     fg_color=COLORS['danger'], hover_color=COLORS['danger_hover'],
                     font=ctk.CTkFont(size=13, weight="bold"),
                     corner_radius=8, command=dialog.destroy).pack(side="left", padx=10)
    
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
        dialog.geometry("650x700")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.transient(self)
        
        main_frame = ctk.CTkFrame(dialog, fg_color="white", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(main_frame, text="✏️ Sửa Thông Tin Cán Bộ",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    text_color=COLORS['text_dark']).pack(pady=(15, 10))
        
        scroll_frame = ctk.CTkScrollableFrame(main_frame, fg_color="transparent", height=550)
        scroll_frame.pack(fill="both", expand=True, padx=20)
        
        units = self.db.get_all_units()
        unit_names = [unit[1] for unit in units]
        
        fields = {}
        
        personal_frame = ctk.CTkFrame(scroll_frame, fg_color="#f8f9fa", corner_radius=10)
        personal_frame.pack(fill="x", pady=10, padx=5)
        ctk.CTkLabel(personal_frame, text="📋 Thông Tin Cá Nhân",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=15, pady=(10, 5))
        
        row1 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row1, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Họ Tên:", anchor="w").pack(fill="x")
        fields['name'] = ctk.CTkEntry(col1, height=32)
        fields['name'].insert(0, person_data[2] or "")
        fields['name'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row1, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Ngày Sinh:", anchor="w").pack(fill="x")
        fields['dob'] = ctk.CTkEntry(col2, height=32)
        fields['dob'].insert(0, person_data[4] or "")
        fields['dob'].pack(fill="x", pady=(2, 0))
        
        row2 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row2, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Dân Tộc:", anchor="w").pack(fill="x")
        fields['ethnicity'] = ctk.CTkComboBox(col1, height=32,
                                             values=["Kinh", "Tày", "Thái", "Mông", "Khmer", "Hoa", "Nùng", "Khác"])
        fields['ethnicity'].set(person_data[5] or "Kinh")
        fields['ethnicity'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row2, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Tôn Giáo:", anchor="w").pack(fill="x")
        fields['religion'] = ctk.CTkComboBox(col2, height=32,
                                            values=["Không", "Đảng Viên", "Phật Giáo", "Công Giáo", "Tin Lành", "Khác"])
        fields['religion'].set(person_data[6] or "Không")
        fields['religion'].pack(fill="x", pady=(2, 0))
        
        row3 = ctk.CTkFrame(personal_frame, fg_color="transparent")
        row3.pack(fill="x", padx=15, pady=(5, 15))
        
        col1 = ctk.CTkFrame(row3, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Học Vấn:", anchor="w").pack(fill="x")
        fields['education'] = ctk.CTkComboBox(col1, height=32,
                                             values=["Trung Học", "Cao Đẳng", "Đại Học", "Thạc Sĩ", "Tiến Sĩ"])
        fields['education'].set(person_data[7] or "Trung Học")
        fields['education'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row3, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Tình Trạng Tài Chính:", anchor="w").pack(fill="x")
        fields['financial'] = ctk.CTkComboBox(col2, height=32,
                                             values=["Bình Thường", "Khó Khăn"])
        fields['financial'].set(person_data[8] or "Bình Thường")
        fields['financial'].pack(fill="x", pady=(2, 0))
        
        service_frame = ctk.CTkFrame(scroll_frame, fg_color="#f8f9fa", corner_radius=10)
        service_frame.pack(fill="x", pady=10, padx=5)
        ctk.CTkLabel(service_frame, text="⭐ Thông Tin Công Tác",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=15, pady=(10, 5))
        
        row4 = ctk.CTkFrame(service_frame, fg_color="transparent")
        row4.pack(fill="x", padx=15, pady=5)
        
        col1 = ctk.CTkFrame(row4, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Đơn Vị:", anchor="w").pack(fill="x")
        fields['unit'] = ctk.CTkComboBox(col1, height=32, values=unit_names)
        fields['unit'].set(person_data[11] or "")
        fields['unit'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row4, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(col2, text="Cấp Bậc:", anchor="w").pack(fill="x")
        fields['rank'] = ctk.CTkComboBox(col2, height=32,
                                        values=["Binh Nhất", "Binh Nhì", "Hạ Sĩ", "Trung Sĩ", "Thượng Sĩ", 
                                               "Thiếu Úy", "Trung Úy", "Thượng Úy", "Đại Úy", "Thiếu Tá", 
                                               "Trung Tá", "Thượng Tá", "Đại Tá"])
        fields['rank'].set(person_data[3] or "")
        fields['rank'].pack(fill="x", pady=(2, 0))
        
        row5 = ctk.CTkFrame(service_frame, fg_color="transparent")
        row5.pack(fill="x", padx=15, pady=(5, 15))
        
        col1 = ctk.CTkFrame(row5, fg_color="transparent")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 10))
        ctk.CTkLabel(col1, text="Ngày Nhập Ngũ:", anchor="w").pack(fill="x")
        fields['join_date'] = ctk.CTkEntry(col1, height=32)
        fields['join_date'].insert(0, person_data[10] or "")
        fields['join_date'].pack(fill="x", pady=(2, 0))
        
        col2 = ctk.CTkFrame(row5, fg_color="transparent")
        col2.pack(side="left", fill="x", expand=True)
        
        fields['image_path'] = person_data[9] or ""
        
        def select_image():
            file_path = filedialog.askopenfilename(
                title="Chọn Ảnh",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
            )
            if file_path:
                fields['image_path'] = file_path
                image_btn.configure(text=f"📷 {os.path.basename(file_path)[:20]}...")
        
        current_img = os.path.basename(fields['image_path'])[:20] if fields['image_path'] else "Chọn Ảnh"
        image_btn = ctk.CTkButton(col2, text=f"📷 {current_img}", height=32,
                                 fg_color="#9e9e9e", hover_color="#757575",
                                 command=select_image)
        ctk.CTkLabel(col2, text="Ảnh Hồ Sơ:", anchor="w").pack(fill="x")
        image_btn.pack(fill="x", pady=(2, 0))
        
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(pady=15)
        
        def save_personnel():
            unit_name = fields['unit'].get()
            unit = self.db.get_unit_by_name(unit_name)
            if not unit:
                messagebox.showerror("Lỗi", "Vui lòng chọn đơn vị!")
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
        
        ctk.CTkButton(btn_frame, text="💾 Lưu", width=120, height=40,
                     fg_color=COLORS['primary'], hover_color=COLORS['primary_hover'],
                     font=ctk.CTkFont(size=13, weight="bold"),
                     corner_radius=8, command=save_personnel).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="❌ Hủy", width=120, height=40,
                     fg_color=COLORS['danger'], hover_color=COLORS['danger_hover'],
                     font=ctk.CTkFont(size=13, weight="bold"),
                     corner_radius=8, command=dialog.destroy).pack(side="left", padx=10)
    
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
        dialog.geometry("500x650")
        dialog.resizable(False, False)
        dialog.grab_set()
        dialog.transient(self)
        
        main_frame = ctk.CTkFrame(dialog, fg_color="white", corner_radius=0)
        main_frame.pack(fill="both", expand=True)
        
        header = ctk.CTkFrame(main_frame, fg_color=COLORS['primary'], height=80)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="👤 HỒ SƠ CÁN BỘ",
                    font=ctk.CTkFont(size=20, weight="bold"),
                    text_color="white").pack(expand=True)
        
        content = ctk.CTkScrollableFrame(main_frame, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=20, pady=15)
        
        photo_frame = ctk.CTkFrame(content, fg_color="#f5f5f5", corner_radius=10, height=180)
        photo_frame.pack(fill="x", pady=(0, 15))
        photo_frame.pack_propagate(False)
        
        if person_data[9] and os.path.exists(person_data[9]):
            try:
                img = Image.open(person_data[9])
                img = img.resize((150, 150), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = ctk.CTkLabel(photo_frame, image=photo, text="")
                img_label.image = photo
                img_label.pack(expand=True, pady=15)
            except:
                ctk.CTkLabel(photo_frame, text="📷\nẢnh không khả dụng", 
                           font=ctk.CTkFont(size=14),
                           text_color="#666").pack(expand=True)
        else:
            ctk.CTkLabel(photo_frame, text="📷\nChưa có ảnh", 
                       font=ctk.CTkFont(size=14),
                       text_color="#666").pack(expand=True)
        
        info_items = [
            ("ID", person_data[0]),
            ("Họ Tên", person_data[2]),
            ("Cấp Bậc", person_data[3]),
            ("Đơn Vị", person_data[11]),
            ("Ngày Sinh", person_data[4]),
            ("Dân Tộc", person_data[5]),
            ("Tôn Giáo", person_data[6]),
            ("Học Vấn", person_data[7]),
            ("Tình Trạng Tài Chính", person_data[8]),
            ("Ngày Nhập Ngũ", person_data[10])
        ]
        
        for label, value in info_items:
            row = ctk.CTkFrame(content, fg_color="transparent")
            row.pack(fill="x", pady=3)
            ctk.CTkLabel(row, text=f"{label}:", width=150, anchor="w",
                        font=ctk.CTkFont(weight="bold"),
                        text_color="#555").pack(side="left")
            ctk.CTkLabel(row, text=str(value) if value else "—", anchor="w",
                        text_color=COLORS['text_dark']).pack(side="left", fill="x", expand=True)
        
        ctk.CTkButton(main_frame, text="Đóng", width=120, height=35,
                     fg_color="#757575", hover_color="#616161",
                     corner_radius=8, command=dialog.destroy).pack(pady=15)
    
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
            messagebox.showinfo("Thành Công", f"Đã xuất dữ liệu ra Excel!")
            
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
            messagebox.showinfo("Thành Công", f"Đã xuất dữ liệu ra CSV!")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất CSV: {str(e)}")

if __name__ == "__main__":
    app = MilitaryPersonnelApp()
    app.mainloop()
