import tkinter as tk
from app import Data

window = tk.Tk()
df = Data("students_performance_extended.csv")

window.title("Students performance analyze")
window.geometry("1500x700")

def changeActiveNav(name):
    df.changeActiveNav(name)
    active_col_name.config(text=df.format_col_name(name).capitalize())
    column_data.delete("1.0", tk.END)
    column_data.insert(tk.END, df.get_col_info())
    print(df.get_col_info())

header_label = tk.Label(window, text="Students performance analyzes", font=15)
header_label.place(x=10,y=10)

for i in range(1,len(df.columns)):
    nav_btn = tk.Button(window, text=df.columns[i], width=15,
                        command=lambda col=df.columns[i]: changeActiveNav(col))
    nav_btn.place(x=-110+120*i, y=50)

active_col_name = tk.Label(window, text="You have not selected any column yet.",font=20)
active_col_name.place(x=10,y=90)

# Scrollbar column_data uchun
scrollbar1 = tk.Scrollbar(window)
scrollbar1.place(x=370, y=130, height=200)

column_data = tk.Text(window, width=40, height=15, yscrollcommand=scrollbar1.set)
column_data.place(x=10,y=130)
scrollbar1.config(command=column_data.yview)

# Scrollbar main_data uchun
scrollbar2 = tk.Scrollbar(window)
scrollbar2.place(x=1480, y=130, height=300)

main_data = tk.Text(window, width=150, height=20, yscrollcommand=scrollbar2.set)
main_data.insert(tk.END, df.corr().to_string())
main_data.insert(tk.END, "\n\nRecords:\n\n")
main_data.insert(tk.END, df.records())
main_data.place(x=400,y=130)
scrollbar2.config(command=main_data.yview)

graphs_label = tk.Label(window, text="Grafiklar", font=20)
graphs_label.place(x=10, y=500)
study_hours_vs_score_graph = tk.Button(window, text="Haftalik o'qish vaqti natijaga ta'siri", command=df.study_hours_vs_score_graph())
study_hours_vs_score_graph.place(x=10, y=550)

window.mainloop()