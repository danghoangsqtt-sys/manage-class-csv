# Military Personnel Management System

## Project Overview
Desktop application for managing military personnel records built with Python and CustomTkinter. This system provides a complete solution for tracking military units and personnel with Vietnamese language support.

## Recent Changes
- **November 27, 2025**: Major UI redesign with Modern Design System
  - Sidebar navigation with Unicode icons instead of tabs
  - Dashboard with colorful KPI cards and embedded Matplotlib charts
  - System auto dark/light mode with dark blue accent theme
  - 2-column grid layouts for forms with LabelFrames grouping
  - Striped row tables with right-click context menus
  - Styled buttons (primary blue, danger red, success green)
- **November 27, 2025**: Initial implementation completed
  - Database module with SQLite backend
  - Complete GUI with three main modules (Dashboard, Units, Personnel)
  - Import/Export functionality with Unicode support
  - Sample data file for testing

## Architecture
- **Framework**: CustomTkinter (modern Tkinter GUI)
- **Database**: SQLite with two tables (units, personnel)
- **Data Processing**: Pandas for CSV/Excel operations
- **Charts**: Matplotlib with TkAgg backend for analytics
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
1. **Dashboard**: Real-time KPI cards + Pie chart (ethnicity) + Bar chart (ranks)
2. **Unit Management**: CRUD with striped table, right-click context menu
3. **Personnel Management**: 2-column forms, advanced filtering, search, photo upload
4. **Import/Export**: CSV import (auto-creates units), Excel/CSV export with UTF-8 support
5. **Profile Photos**: Upload and display personnel photos in detail view

## UI Design System
- **Navigation**: Left sidebar with dark blue background (#1a1a2e)
- **Theme**: System auto dark/light mode, dark-blue color theme
- **Cards**: Rounded corners, solid color backgrounds (blue, orange, green, red)
- **Forms**: 2-column grid with LabelFrame grouping (Personal Info, Service Info)
- **Tables**: Striped rows, sticky headers, right-click context menus
- **Buttons**: Primary (#1976d2), Danger (#d32f2f), Success (#388e3c)

## Technical Details
- Uses parameterized SQL queries for security
- UTF-8-BOM encoding for Vietnamese character support
- Sidebar navigation with dynamic content switching
- Modal dialogs for add/edit operations
- Embedded Matplotlib charts for visual analytics
- Real-time dashboard updates after data changes

## User Preferences
- All UI text in Vietnamese
- Professional military-style interface
- Modern flat design with dark blue theme
- System auto dark/light mode
