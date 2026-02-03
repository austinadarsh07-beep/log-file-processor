import re
import pandas as pd
import matplotlib.pyplot as plt

def file_reader(filename):
    with open(filename,'r') as f:
        for line in f:
            yield line.strip()

text_pattern  = re.compile(
    r'(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) '
    r'(?P<level>\w+) '
    r'(?P<code>\d{3}) '
    r'(?P<message>.+)'
)

def reg(log_lines):
    for line in log_lines:
        match = text_pattern.match(line)
        if match:
            yield match.groupdict()

log_txt = list(file_reader("log_input.txt"))
x = list(reg(log_txt))

df = pd.DataFrame(x)
df["timestamp"] = pd.to_datetime(df["timestamp"])
error_df = df[df["level"] == "ERROR"]
error_df["hour"] = error_df["timestamp"].dt.hour
code_df = df["timestamp"].dt.hour

#FUNCTIONS 

def display_dataframe():
    print("-"*30,"LOG","-"*30)
    print(df)

def peak_errors():
    peak_hours = error_df["hour"].value_counts()
    print("Peak error hours:")
    print(peak_hours)
    peak_hours.sort_index().plot(kind="bar")
    plt.xlabel("Hour of day")
    plt.ylabel("No. Of Errors")
    plt.title("Peak Error Hours")
    plt.show()

def total_req_per_hour():
    global code_df
    code_df = code_df.value_counts()
    print("Most Request per Hour")
    print(code_df)
    code_df.sort_index().plot(kind="line")
    plt.xlabel("Hour of day")
    plt.ylabel("Requests")
    plt.title("Total Requests per Hour")
    plt.show()

def summary():
    print("\n--- SUMMARY REPORT ---")
    print("Total logs:", len(df))
    print("Total errors:", len(error_df))
    print("-"*50)
    print("Most common error code:")
    print(error_df["code"].value_counts().head(1))
    print("-"*50)
    print("Most requests in the hour:")
    print(df["timestamp"].dt.hour.value_counts().head(1))
    print("-"*50)

print("""Request
1.Display logs
2.Display Peak Errors with Graph
3.Display Total Request Per Hour
4.Display summary report
5.Type any other character to exit""")
inp = int(input(""))

choice = display_dataframe() if inp==1 else peak_errors()\
    if inp ==2 else total_req_per_hour() if inp==3 else summary() if inp ==4 else print("Code Terminated")