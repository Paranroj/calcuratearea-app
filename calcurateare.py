import tkinter as tk
from tkinter import messagebox

def calculate_area():
    try:
        width = float(width_entry.get())
        length = float(length_entry.get())

        if width <= 0 or length <= 0:
            messagebox.showerror("ข้อผิดพลาด", "ความกว้างและความยาวต้องเป็นค่าบวก")
            return  
        area = width * length
        result_label.config(text=f"พื้นที่สี่เหลี่ยมผืนผ้า: {area:.2f} ตารางหน่วย")

    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณาป้อนตัวเลขที่ถูกต้องสำหรับความกว้างและความยาว")
    except Exception as e:
        messagebox.showerror("ข้อผิดพลาด", f"เกิดข้อผิดพลาด: {e}")
        
app = tk.Tk()
app.title("เครื่องคำนวณพื้นที่สี่เหลี่ยมผืนผ้า")

tk.Label(app, text="ความกว้าง:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
width_entry = tk.Entry(app)
width_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(app, text="ความยาว:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
length_entry = tk.Entry(app)
length_entry.grid(row=1, column=1, padx=10, pady=10)

calculate_button = tk.Button(app, text="คำนวณพื้นที่", command=calculate_area)
calculate_button.grid(row=2, column=0, columnspan=2, pady=15)

result_label = tk.Label(app, text="พื้นที่สี่เหลี่ยมผืนผ้า: -")
result_label.grid(row=3, column=0, columnspan=2, pady=10)
app.mainloop()