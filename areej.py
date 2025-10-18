import tkinter as tk
from tkinter import messagebox

# الصفحة الرئيسية مع التوعية
def main_page():
    root.destroy()  # يغلق صفحة البداية
    main = tk.Tk()
    main.title("التوعية بسرطان الثدي")
    main.geometry("500x400")
    main.configure(bg="#FFC0CB")  # وردي

    # نص البداية
    label_intro = tk.Label(main, text="صحتك تهمنا 💗", font=("Arial", 20, "bold"), bg="#FFC0CB")
    label_intro.pack(pady=20)

    # نص المعلومات التوعوية
    facts = [
        "الفحص المبكر يمكن أن ينقذ حياتك.",
        "احرصي على فحص الثدي ذاتياً مرة كل شهر.",
        "الأعراض تشمل تغيرات في شكل الثدي أو وجود كتل.",
        "تذكري أن الفحص الدوري لدى الطبيب مهم."
    ]
    
    for fact in facts:
        fact_label = tk.Label(main, text=fact, font=("Arial", 14), bg="#FFC0CB", anchor="w", justify="left")
        fact_label.pack(fill="both", padx=20, pady=5)

    main.mainloop()

# صفحة البداية
root = tk.Tk()
root.title("التوعية بسرطان الثدي")
root.geometry("500x400")
root.configure(bg="#FFC0CB")  # وردي

# شعار سرطان الثدي (تقدر تحط صورة شعار عندك)
label_logo = tk.Label(root, text="🎀", font=("Arial", 50), bg="#FFC0CB")
label_logo.pack(pady=50)

# زر للدخول للصفحة الرئيسية
btn_start = tk.Button(root, text="ابدأ", font=("Arial", 16), bg="white", fg="pink", command=main_page)
btn_start.pack(pady=20)

root.mainloop()