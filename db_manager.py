import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="database/military_personnel.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS units (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_name TEXT UNIQUE NOT NULL,
                description TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS personnel (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_id INTEGER,
                full_name TEXT NOT NULL,
                rank TEXT,
                date_of_birth TEXT,
                ethnicity TEXT,
                religion TEXT,
                education_level TEXT,
                financial_status TEXT,
                image_path TEXT,
                join_date TEXT,
                FOREIGN KEY (unit_id) REFERENCES units (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_unit(self, unit_name, description=""):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO units (unit_name, description) VALUES (?, ?)", 
                         (unit_name, description))
            conn.commit()
            unit_id = cursor.lastrowid
            conn.close()
            return unit_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_unit_by_name(self, unit_name):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM units WHERE unit_name = ?", (unit_name,))
        unit = cursor.fetchone()
        conn.close()
        return unit
    
    def get_all_units(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM units ORDER BY unit_name")
        units = cursor.fetchall()
        conn.close()
        return units
    
    def update_unit(self, unit_id, unit_name, description):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE units SET unit_name = ?, description = ? WHERE id = ?", 
                         (unit_name, description, unit_id))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            conn.close()
            return False
    
    def delete_unit(self, unit_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM personnel WHERE unit_id = ?", (unit_id,))
        cursor.execute("DELETE FROM units WHERE id = ?", (unit_id,))
        conn.commit()
        conn.close()
    
    def add_personnel(self, unit_id, full_name, rank, date_of_birth, ethnicity, 
                     religion, education_level, financial_status, image_path="", join_date=None):
        if join_date is None:
            join_date = datetime.now().strftime("%Y-%m-%d")
        
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO personnel (unit_id, full_name, rank, date_of_birth, ethnicity, 
                                 religion, education_level, financial_status, image_path, join_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (unit_id, full_name, rank, date_of_birth, ethnicity, religion, 
              education_level, financial_status, image_path, join_date))
        conn.commit()
        personnel_id = cursor.lastrowid
        conn.close()
        return personnel_id
    
    def get_all_personnel(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.*, u.unit_name 
            FROM personnel p
            LEFT JOIN units u ON p.unit_id = u.id
            ORDER BY p.full_name
        ''')
        personnel = cursor.fetchall()
        conn.close()
        return personnel
    
    def get_personnel_by_unit(self, unit_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.*, u.unit_name 
            FROM personnel p
            LEFT JOIN units u ON p.unit_id = u.id
            WHERE p.unit_id = ?
            ORDER BY p.full_name
        ''', (unit_id,))
        personnel = cursor.fetchall()
        conn.close()
        return personnel
    
    def update_personnel(self, personnel_id, unit_id, full_name, rank, date_of_birth, 
                        ethnicity, religion, education_level, financial_status, image_path, join_date):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE personnel 
            SET unit_id = ?, full_name = ?, rank = ?, date_of_birth = ?, ethnicity = ?, 
                religion = ?, education_level = ?, financial_status = ?, image_path = ?, join_date = ?
            WHERE id = ?
        ''', (unit_id, full_name, rank, date_of_birth, ethnicity, religion, 
              education_level, financial_status, image_path, join_date, personnel_id))
        conn.commit()
        conn.close()
    
    def delete_personnel(self, personnel_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM personnel WHERE id = ?", (personnel_id,))
        conn.commit()
        conn.close()
    
    def search_personnel(self, search_term):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.*, u.unit_name 
            FROM personnel p
            LEFT JOIN units u ON p.unit_id = u.id
            WHERE p.full_name LIKE ? OR p.rank LIKE ?
            ORDER BY p.full_name
        ''', (f'%{search_term}%', f'%{search_term}%'))
        personnel = cursor.fetchall()
        conn.close()
        return personnel
    
    def filter_personnel(self, ethnicity=None, religion=None, education=None, financial_status=None, unit_id=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT p.*, u.unit_name 
            FROM personnel p
            LEFT JOIN units u ON p.unit_id = u.id
            WHERE 1=1
        '''
        params = []
        
        if ethnicity:
            query += " AND p.ethnicity = ?"
            params.append(ethnicity)
        if religion:
            query += " AND p.religion = ?"
            params.append(religion)
        if education:
            query += " AND p.education_level = ?"
            params.append(education)
        if financial_status:
            query += " AND p.financial_status = ?"
            params.append(financial_status)
        if unit_id:
            query += " AND p.unit_id = ?"
            params.append(unit_id)
        
        query += " ORDER BY p.full_name"
        
        cursor.execute(query, params)
        personnel = cursor.fetchall()
        conn.close()
        return personnel
    
    def get_statistics(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM personnel")
        total_personnel = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(DISTINCT id) FROM units")
        total_units = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM personnel WHERE religion LIKE '%Đảng%'")
        party_members = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM personnel WHERE ethnicity NOT IN ('Kinh', '')")
        minorities = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total_personnel': total_personnel,
            'total_units': total_units,
            'party_members': party_members,
            'minorities': minorities
        }
    
    def get_unit_statistics(self, unit_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM personnel WHERE unit_id = ?", (unit_id,))
        count = cursor.fetchone()[0]
        
        conn.close()
        return count
