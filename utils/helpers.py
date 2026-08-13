from datetime import datetime
import openpyxl
import psycopg2
import psycopg2.extras


def read_student_data_from_excel(
    file_path: str = "C:/Users/Alon/Desktop/Test-DB.xlsx", row: int = 2
) -> dict:
    """Reads a single row of student data from an Excel spreadsheet and returns it as a parsed dictionary."""
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active

    # Extract raw values
    fname = sheet.cell(row=row, column=1).value
    lname = sheet.cell(row=row, column=2).value
    email = sheet.cell(row=row, column=3).value
    gender_raw = sheet.cell(row=row, column=4).value

    # Parse mobile number (preserve leading zero if needed)
    mobile = str(sheet.cell(row=row, column=5).value)
    if len(mobile) == 9 and not mobile.startswith("0"):
        mobile = f"0{mobile}"

    # Date parsing
    dob_cell_value = sheet.cell(row=row, column=6).value
    
    # Check if openpyxl already converted it to a datetime object
    if isinstance(dob_cell_value, datetime):
        db_date_of_birth = dob_cell_value.date()
        year = str(db_date_of_birth.year)
    else:
        # Fallback if it is still a plain string like "11 Aug 2026"
        dob_raw = str(dob_cell_value)
        year = dob_raw.split(" ")[-1]
        db_date_of_birth = datetime.strptime(dob_raw, "%d %b %Y").date()

    # Split comma-separated strings into clean lists
    subjects_raw = sheet.cell(row=row, column=7).value or ""
    subjects = [s.strip() for s in subjects_raw.split(",") if s.strip()]

    hobbies_raw = sheet.cell(row=row, column=8).value or ""
    hobbies = [h.strip().lower() for h in hobbies_raw.split(",") if h.strip()]

    picture = sheet.cell(row=row, column=9).value
    address = sheet.cell(row=row, column=10).value
    state = sheet.cell(row=row, column=11).value
    city = sheet.cell(row=row, column=12).value

    wb.close()

    return {
        "fname": fname,
        "lname": lname,
        "email": email,
        "gender_raw": gender_raw,
        "gender": gender_raw.lower() if gender_raw else "",
        "mobile": mobile,
        "year": year,
        "db_date_of_birth": db_date_of_birth,
        "subjects": subjects,
        "hobbies": hobbies,
        "picture": picture,
        "address": address,
        "state": state,
        "city": city,
    }


def insert_student_to_db(student_data: dict, db_config: dict) -> None:
    """Inserts a student record dictionary into the PostgreSQL database."""
    insert_query = """
        INSERT INTO student_registrations (
            first_name, last_name, email, gender, mobile_number, 
            date_of_birth, subjects, hobbies, picture_file_path, 
            current_address, state, city
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    record_to_insert = (
        student_data["fname"],
        student_data["lname"],
        student_data["email"],
        student_data["gender_raw"],
        student_data["mobile"],
        student_data["db_date_of_birth"],
        student_data["subjects"],
        student_data["hobbies"],
        student_data["picture"],
        student_data["address"],
        student_data["state"],
        student_data["city"],
    )

    try:
        with psycopg2.connect(**db_config) as conn:
            with conn.cursor() as cursor:
                cursor.execute(insert_query, record_to_insert)
            conn.commit()
    except psycopg2.Error as e:
        raise RuntimeError(f"Database insertion failed: {e}")

def get_student_from_db_by_email(email: str, db_config: dict) -> dict:
    """Fetches a student record from the database by email and returns it as a dictionary."""
    
    # We order by 'id DESC' and limit to 1 to get the most recently inserted row
    query = "SELECT * FROM student_registrations WHERE email = %s ORDER BY id DESC LIMIT 1"
    
    try:
        with psycopg2.connect(**db_config) as conn:
            # DictCursor allows us to access columns by their name instead of index numbers (0, 1, 2)
            with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cursor:
                cursor.execute(query, (email,))
                record = cursor.fetchone()
                
                # Convert to a standard Python dictionary if a record was found
                return dict(record) if record else None
                
    except psycopg2.Error as e:
        raise RuntimeError(f"Database fetch failed: {e}")