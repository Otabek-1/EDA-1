import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class Data:
    def __init__(self,data):
        self.df = pd.read_csv(data)
        self.columns = self.df.columns.to_list()
        self.active_nav = None
        
        # Score ---mean of math score + reading score + writing score
        math_scores = np.array(self.df["math_score"].to_list())
        reading_scores = np.array(self.df["reading_score"].to_list())
        writing_scores = np.array(self.df["writing_score"].to_list())
        self.scores = (math_scores+reading_scores+writing_scores)/3

    def __str__(self):
        return self.df.head().to_string()
    
    def format_col_name(self,name):
        res=name.split("_")
        
        return " ".join(res)

    def changeActiveNav(self,name):
        self.active_nav = name
    
    def get_col_info(self):
        active = self.active_nav
        if not active == None:
            res=""
            dtype = self.df[active].dtype
            val_counts = self.df[active].isnull().to_list()
            if dtype == "int64":
                res+=f"Column data is numeric\n"
                res+=f"Dtype: {dtype}\n"
                res+=f"Mean: {self.df[active].mean()}\n"
                res+=f"Median: {self.df[active].median()}\n"
                res+=f"Max number: {self.df[active].max()}\n"
                res+=f"Min number: {self.df[active].min()}\n"
                res+=f"Value count: {self.df[active].count()}\n"
                res+=f"Non-null count: {val_counts.count(False)}\n"
                
            else:
                res+="Column data is not numeric\n"
                res+=f"Dtype: {dtype}\n"
                res+=f"Value count: {self.df[active].count()}\n"
                res+=f"Non-null count: {val_counts.count(False)}\n"
            return res
        return None
    
    def corr(self):
        return self.df.corr(numeric_only=True)
    
    def records(self):
        res=""
        low_attendance_percent = self.df.iloc[self.df["attendance_percent"].idxmin()]
        res+=f"Eng kam e'tibor bergan: {low_attendance_percent}\n\n"
        
        percent_group = self.df.groupby("internet_access")
        has_internet_access_avarage_attendance_percent = percent_group.get_group("yes")['attendance_percent'].mean()
        has_not_internet_access_avarage_attengance_percent = percent_group.get_group("no")['attendance_percent'].mean()
        res+=f"Internet access mavjud o'quvchilarda o'rtacha e'tibor (foizda): {has_internet_access_avarage_attendance_percent}\n\n"
        res+=f"Internet access mavjud bo'lmagan o'quvchilarda o'rtacha e'tibor (foizda): {has_not_internet_access_avarage_attengance_percent}\n\n"
        return res
    
    def study_hours_vs_score_graph(self):
        x = self.df["study_hours_per_week"].to_list()
        y = self.scores
        
        plt.scatter(x,y)
        plt.title("Study hours per week vs Score")
        plt.xlabel("Study hours per week")
        plt.ylabel("Score")
        
        plt.show()