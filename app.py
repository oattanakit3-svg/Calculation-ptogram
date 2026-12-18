import math
from datetime import date
from flask import Flask, render_template, request

app = Flask(__name__)

MENU_ITEMS = {
    "1": "หาพื้นที่สี่เหลี่ยม (Rectangle Area)",
    "2": "หาพื้นที่สามเหลี่ยม (Triangle Area)",
    "3": "หาพื้นที่วงกลม (Circle Area)",
    "4": "หาค่าภาษี (VAT 7%)",
    "5": "หาค่าเฉลี่ย (Average)",
    "6": "เครื่องคิดเลข",
    "7": "หาค่ายกกำลังสอง",
    "8": "คำนวณราคาที่ต้องจ่ายจากส่วนลด",
    "9": "โปรแกรมคำนวณเงินเดือน",
    "10": "โปรแกรมคำนวณดอกเบี้ยเงินฝาก",
    "11": "โปรแกรมคำนวณค่าใช้จ่ายรายวัน",
    "12": "โปรแกรมคำนวณจำนวนวันที่เหลือถึงสิ้นปี",
    "13": "โปรแกรมคำนวณปริมาณน้ำดื่ม",
    "14": "โปรแกรมแปลงวันเป็นชั่วโมง",
    "15": "โปรแกรมคำนวณจำนวนหน้าหนังสือที่อ่าน",
}


def to_float(form, key):
    val = form.get(key, "").strip()
    if val == "":
        raise ValueError("กรุณากรอกข้อมูลให้ครบ")
    return float(val)


def calculate(choice, form):
    if choice == "1":
        length = to_float(form, "length")
        width = to_float(form, "width")
        return f"พื้นที่ของสี่เหลี่ยมคือ: {length * width}"

    if choice == "2":
        base = to_float(form, "base")
        height = to_float(form, "height")
        return f"พื้นที่ของสามเหลี่ยมคือ: {0.5 * base * height}"

    if choice == "3":
        radius = to_float(form, "radius")
        return f"พื้นที่ของวงกลมคือ: {math.pi * radius ** 2}"

    if choice == "4":
        price = to_float(form, "price")
        vat = price * 0.07
        total_price = price + vat
        return (
            f"ราคาสินค้า: {price:.2f} บาท | "
            f"ภาษีมูลค่าเพิ่ม (7%): {vat:.2f} บาท | "
            f"ราคารวมสุทธิ: {total_price:.2f} บาท"
        )

    if choice == "5":
        raw = form.get("numbers", "")
        numbers = [float(x.strip()) for x in raw.split(",") if x.strip()]
        if not numbers:
            raise ValueError("กรุณากรอกตัวเลขอย่างน้อย 1 จำนวน")
        return f"ค่าเฉลี่ยคือ: {sum(numbers) / len(numbers)}"

    if choice == "6":
        op = form.get("op", "1")
        num1 = to_float(form, "num1")
        num2 = to_float(form, "num2")
        if op == "1":
            return f"ผลลัพธ์: {num1} + {num2} = {num1 + num2}"
        if op == "2":
            return f"ผลลัพธ์: {num1} - {num2} = {num1 - num2}"
        if op == "3":
            return f"ผลลัพธ์: {num1} * {num2} = {num1 * num2}"
        if op == "4":
            if num2 == 0:
                return "ข้อผิดพลาด: ไม่สามารถหารด้วยศูนย์ได้"
            return f"ผลลัพธ์: {num1} / {num2} = {num1 / num2}"
        raise ValueError("เลือกเครื่องหมายไม่ถูกต้อง")

    if choice == "7":
        num = to_float(form, "num")
        return f"เลขยกกำลังสองของ {num} คือ {num ** 2}"

    if choice == "8":
        original_price = to_float(form, "original_price")
        discount_percent = to_float(form, "discount_percent")
        discount_amount = (original_price * discount_percent) / 100
        final_price = original_price - discount_amount
        return (
            f"ราคาเต็ม: {original_price:,.2f} บาท | "
            f"ส่วนลด: {discount_percent}% (ลดไป {discount_amount:,.2f} บาท) | "
            f"ราคาที่ต้องจ่ายสุทธิ: {final_price:,.2f} บาท"
        )

    if choice == "9":
        days = int(to_float(form, "days"))
        money = to_float(form, "money")
        return f"เงินเดือนทั้งหมด = {days * money} บาท"

    if choice == "10":
        money = to_float(form, "money")
        rate = to_float(form, "rate")
        years = int(to_float(form, "years"))
        interest = money * rate * years / 100
        return f"ดอกเบี้ยที่ได้รับ = {interest} บาท"

    if choice == "11":
        money = to_float(form, "money")
        days = int(to_float(form, "days"))
        return f"ค่าใช้จ่ายทั้งหมด = {money * days} บาท"

    if choice == "12":
        today = date.today()
        end_of_year = date(today.year, 12, 31)
        left = (end_of_year - today).days
        return f"วันนี้: {today} | จำนวนวันที่เหลือถึงสิ้นปี = {left} วัน"

    if choice == "13":
        weight = to_float(form, "weight")
        return f"ปริมาณน้ำโดยประมาณ = {weight * 35} มิลลิลิตร"

    if choice == "14":
        days = int(to_float(form, "days"))
        return f"จำนวนชั่วโมง = {days * 24} ชั่วโมง"

    if choice == "15":
        days = int(to_float(form, "days"))
        pages = int(to_float(form, "pages"))
        return f"จำนวนหน้าที่อ่านทั้งหมด = {days * pages}"

    raise ValueError("โปรดเลือกหมายเลขเมนูที่ถูกต้อง")


@app.route("/", methods=["GET", "POST"])
def index():
    choice = request.form.get("choice", "1") if request.method == "POST" else request.args.get("choice", "1")
    if choice not in MENU_ITEMS:
        choice = "1"

    result = None
    error = None

    if request.method == "POST":
        try:
            result = calculate(choice, request.form)
        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        menu_items=MENU_ITEMS,
        choice=choice,
        result=result,
        error=error,
        form_data=request.form.to_dict() if request.method == "POST" else {},
    )


if __name__ == "__main__":
    app.run(debug=True)