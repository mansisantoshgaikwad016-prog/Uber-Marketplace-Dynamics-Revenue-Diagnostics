import os
import matplotlib.pyplot as plt
import pandas as pd

# 1. Target your exact active project dataset
file_path = r"C:\Users\mansi gaikwad\OneDrive\Desktop\Mansi\PROJE TS\UberDATA.xlsx"
df = pd.read_excel(file_path)

print("📊 Excel data connected successfully. Initializing data engineering...")

# 2. Configure professional modern dark mode canvas styling parameters
plt.style.use("dark_background")
plt.rcParams["figure.facecolor"] = "#121212"
plt.rcParams["axes.facecolor"] = "#121212"
plt.rcParams["text.color"] = "white"
plt.rcParams["axes.labelcolor"] = "white"
plt.rcParams["xtick.color"] = "white"
plt.rcParams["ytick.color"] = "white"

# --- INSIGHT 1: PIE CHART OVERALL DISTRIBUTION ---
print("[INFO] Processing overall ride status market distribution...")
status_counts = df["Status"].value_counts()

plt.figure(figsize=(6, 5))
neon_palette = ["#00E5FF", "#FF9100", "#FF1744"]  # Cyan, Orange, Pink-Red
status_counts.plot(kind="pie", autopct="%1.1f%%", colors=neon_palette, startangle=90, 
                   textprops={'fontsize': 11, 'weight': 'bold'})
plt.title("Uber Supply-Demand: Total Trip Outcomes", fontsize=13, pad=20, weight="bold")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart_pie_distribution.png", dpi=300)
plt.close()

# --- INSIGHT 2: CALCULATE DRIVER EFFICIENCY METRICS ---
print("[INFO] Formatting date-time objects for operational engineering...")
df['Request timestamp'] = pd.to_datetime(df['Request timestamp'], errors='coerce')
df['Drop timestamp'] = pd.to_datetime(df['Drop timestamp'], errors='coerce')

# Calculate total elapsed time strictly in running minutes
df['Duration_Minutes'] = (df['Drop timestamp'] - df['Request timestamp']).dt.total_seconds() / 60
avg_duration = df['Duration_Minutes'].dropna().mean()

# --- TERMINAL EXECUTION SUMMARY REPORT ---
print("\n" + "="*50)
print("             LABMENTIX PROJECT SUMMARY             ")
print("="*50)
print(f"💡 TOTAL LOGGED RIDE REQUESTS : {len(df)}")
print(f"💡 AVERAGE COMPLETED TRIP TIME: {avg_duration:.1f} Minutes\n")

print("📊 DEMAND BY DAY PROFILE:")
print(df["Day"].value_counts())

print("\n📊 UNFULFILLED GAP COUNTS BY STATUS:")
print(status_counts)
print("="*50)
print("🎉 Success! Terminal execution clear. Chart images written to disk.")





# import pandas as pd
# from sqlalchemy import create_engine

# # 1. Load your working dataset
# file_path = r"C:\Users\mansi gaikwad\OneDrive\Desktop\Mansi\PROJE TS\UberDATA.xlsx"
# df = pd.read_excel(file_path)

# # 2. Link directly to your local MySQL 
# # IMPORTANT: Change 'your_root_password' to your actual local MySQL database password!
# username = "root"
# password = "mansi2005"  # <-- Type your actual MySQL password here
# host = "localhost"
# database = "labmentix_uber"

# try:
#     print("🔄 Connecting to MySQL and transferring records...")
#     engine = create_engine(f"mysql+mysqlconnector://{username}:{password}@{host}/{database}")
    
#     # Send data to a clean table named 'uber_analysis'
#     df.to_sql("uber_analysis", con=engine, if_exists="replace", index=False)
#     print("🎉 SUCCESS! All 6,745 data rows are now loaded inside your MySQL database!")
    
# except Exception as e:
#     print("\n❌ Error connecting to MySQL. Check if your password is correct!")
#     print(f"Details: {e}")
