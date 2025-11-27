# Military Personnel Management System

## Project Overview
Desktop application for managing military personnel records built with Python and CustomTkinter. This system provides a complete solution for tracking military units and personnel with Vietnamese language support.

## Recent Changes
- **November 27, 2025**: Initial implementation completed
  - Database module with SQLite backend
  - Complete GUI with three main modules (Dashboard, Units, Personnel)
  - Import/Export functionality with Unicode support
  - Sample data file for testing

## Architecture
- **Framework**: CustomTkinter (modern Tkinter GUI)
- **Database**: SQLite with two tables (units, personnel)
- **Data Processing**: Pandas for CSV/Excel operations
- **Image Handling**: Pillow (PIL) for profile photos

## Project Structure
```
├── main.py              # Main application entry point
├── db_manager.py        # Database operations and queries
├── requirements.txt     # Python dependencies
├── sample_data.csv      # Sample data for testing
├── database/           # SQLite database storage
├── images/             # Personnel profile photos
└── exports/            # Exported Excel/CSV files
```

## Key Features
1. **Dashboard**: Real-time KPI statistics (personnel count, units, party members, minorities)
2. **Unit Management**: Create, read, update, delete military units with personnel counts
3. **Personnel Management**: Complete CRUD operations with advanced filtering and search
4. **Import/Export**: CSV import (auto-creates units), Excel/CSV export with UTF-8 support
5. **Profile Photos**: Upload and display personnel photos

## Technical Details
- Uses parameterized SQL queries for security
- UTF-8-BOM encoding for Vietnamese character support
- Tab-based navigation for intuitive UX
- Modal dialogs for add/edit operations
- Real-time dashboard updates after data changes

## User Preferences
- All UI text in Vietnamese
- Professional military-style interface
- Clean, modern CustomTkinter design
