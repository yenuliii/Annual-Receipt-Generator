from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.colors import Color
from datetime import datetime, date

_ = getSampleStyleSheet()

# insert names here like in example 
students = [
    {"name": "Jane Doe", "amount": 1000.00},
]

SCHOOL_NAME = "Land Park Montessori School"
SCHOOL_ADDRESS = "5700 S. Land Park Drive"
SCHOOL_CITY = "Sacramento, CA 95822"
SCHOOL_PHONE = "(916) 429-1234"
FED_TAX_ID = "99-1754479"

CALENDAR_YEAR = "2025"
DATE_ISSUED_ISO = "2026-01-12"  

DIRECTOR_NAME = "Charunika Jayasena"
DIRECTOR_TITLE = "Director"

OUTPUT_FILE = "land_park_tuition_receipts_official.pdf"

RECEIPT_PREFIX = "RCP"
RECEIPT_NUMBER_YEAR = "2025" # CHANGE THIS 

##############################
#DON'T TOUCH ANYTHING HERE!!!
################################

def money(amount):
    return f"${float(amount):,.2f}"


def receipt_number(i: int) -> str:
  
    return f"{RECEIPT_PREFIX}-{RECEIPT_NUMBER_YEAR}-{str(i + 2345 - 234).zfill(4)}"


def draw_watermark(c: canvas.Canvas, width: float, height: float):
    """
    Light watermark behind content: "Land Park Montessori School"
    """
    c.saveState()


    c.setFillColor(Color(0.98, 0.98, 0.98))
    c.setFont("Courier-Bold", 52)


    c.translate(width / 2, height / 2)
    c.rotate(60)

    c.drawCentredString(0, 0, "Land Park Montessori School")

    c.restoreState()


def draw_rule(c: canvas.Canvas, x_left: float, x_right: float, y: float,
              font_name="Courier", font_size=2):
    """Draw a mono-style heavy rule using box drawing characters, sized to available width."""
    c.setFont(font_name, font_size)
    ch = " ━"
    line = ""
    while stringWidth(line + ch, font_name, font_size) <= (x_right - x_left):
        line += ch
    c.drawString(x_left, y, line)


def draw_center_mono(c: canvas.Canvas, text: str, y: float, width: float,
                     font="Courier-Bold", size=14):
    c.setFont(font, size)
    c.drawCentredString(width / 2, y, text)


def draw_left_mono(c: canvas.Canvas, text: str, x: float, y: float,
                   font="Courier", size=10.5):
    c.setFont(font, size)
    c.drawString(x, y, text)


def wrap_mono(c: canvas.Canvas, text: str, x: float, y: float, max_width: float,
              font="Courier", size=10.5, leading=14):
    """Simple wrap for mono receipt paragraphs."""
    c.setFont(font, size)
    words = (text or "").split()
    if not words:
        return y
    line = ""
    for w in words:
        test = (line + " " + w).strip()
        if stringWidth(test, font, size) <= max_width:
            line = test
        else:
            c.drawString(x, y, line)
            y -= leading
            line = w
    if line:
        c.drawString(x, y, line)
        y -= leading
    return y


def draw_receipt_page(c: canvas.Canvas, width: float, height: float, i: int, student: dict):

    margin_x = 55
    x_left = margin_x
    x_right = width - margin_x
    content_width = x_right - x_left


    draw_watermark(c, width, height)

 
    y = height - 60


    draw_rule(c, x_left, x_right, y)
    y -= 26


    draw_center_mono(c, "OFFICIAL TUITION RECEIPT", y, width, font="Courier-Bold", size=16)
    y -= 22


    draw_rule(c, x_left, x_right, y)
    y -= 28

  
    draw_left_mono(c, SCHOOL_NAME, x_left, y, font="Courier-Bold", size=11.5)
    y -= 16
    draw_left_mono(c, SCHOOL_ADDRESS, x_left, y)
    y -= 14
    draw_left_mono(c, SCHOOL_CITY, x_left, y)
    y -= 14
    draw_left_mono(c, f"Phone: {SCHOOL_PHONE}", x_left, y)
    y -= 14
    draw_left_mono(c, f"Federal Tax ID (EIN): {FED_TAX_ID}", x_left, y)
    y -= 22

    draw_rule(c, x_left, x_right, y)
    y -= 22

   
    rn = receipt_number(i)
    left_meta = f"Receipt Number: {rn}"
    right_meta = f"Date Issued: {DATE_ISSUED_ISO}"

    c.setFont("Courier", 10.5)
    c.drawString(x_left, y, left_meta)
    c.drawRightString(x_right, y, right_meta)
    y -= 18

    draw_rule(c, x_left, x_right, y)
    y -= 26

    draw_left_mono(c, "STUDENT INFORMATION", x_left, y, font="Courier-Bold", size=11.5)
    y -= 18
    draw_left_mono(c, f"Student Name: {student['name']}", x_left, y)
    y -= 14
    draw_left_mono(c, f" ", x_left, y)
    y -= 14


    draw_left_mono(c, "PAYMENT DETAILS", x_left, y, font="Courier-Bold", size=11.5)
    y -= 18
    draw_left_mono(c, f"Calendar Year: {CALENDAR_YEAR}", x_left, y)
    y -= 14
    draw_left_mono(c, f"Total Amount Paid: {money(student['amount'])}", x_left, y)
    y -= 16
    draw_left_mono(c, "Purpose of Payment: Educational Services - Montessori Tuition", x_left, y)
    y -= 24


    draw_left_mono(c, "PAYMENT CONFIRMATION", x_left, y, font="Courier-Bold", size=11.5)
    y -= 18

    para1 = (
        "This receipt confirms that the above-stated amount has been received for educational "
        f"services provided at {SCHOOL_NAME} during the {CALENDAR_YEAR} calendar year."
    )

    y = wrap_mono(c, para1, x_left, y, content_width, font="Courier", size=10.5, leading=14)
    y -= 6


    draw_rule(c, x_left, x_right, y)
    y -= 26


    draw_left_mono(c, "AUTHORIZED SIGNATURE", x_left, y, font="Courier-Bold", size=11.5)
    y -= 20

    c.setFont("Courier", 10.5)
    c.drawString(x_left, y, "                              ")
    y -= 18
    c.drawString(x_left, y, "                              ")
    y -= 18
    c.drawString(x_left, y, "                              ")
    y -= 18
    c.drawString(x_left, y, "                              ")
    y -= 18
    c.drawString(x_left, y, "                              ")
    y -= 18
    c.drawString(x_left, y, "Charunika Jayasena")
    y -= 18
    c.drawString(x_left, y, "Director")
    y -= 22


def main():
    c = canvas.Canvas(OUTPUT_FILE, pagesize=letter)
    width, height = letter

    for i, student in enumerate(students):
        draw_receipt_page(c, width, height, i, student)
        if i < len(students) - 1:
            c.showPage()

    c.save()
    print(f"PDF generated successfully: {OUTPUT_FILE}")
    print(f"Total receipts created: {len(students)}")


if __name__ == "__main__":
    main()
