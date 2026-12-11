from functools import wraps
import time
import pandas as pd


# Decorator: Logging and Execution Time
def my_decorators(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()
        # 1 Functions Name 
        print("Function Name", func.__name__)

        # 2 Extract First Name, Last Name and Company
        # email_part = email.split('@') # ['prakash.sherekar', 'globant.com']
        # first_name , last_name = email_part[0].split(".",1)
        # company = email_part[1].split('.')[0]
        # first_name = first_name.upper()
        # last_name = last_name.upper()
        # company = company.upper()

        # # 3. Print extracted values
        # print("F_Name: ", first_name)
        # print("L_Name: ", last_name)
        # print("Company: ", company)
        # print("Email: ", email)
        # print("Years of Experince: ", years_of_experince)
        # print("Salary: ", salary)

        # 4. Execute original function
        result = func(*args, **kwargs)

        end_time = time.perf_counter()
        execution_time = end_time - start_time
        print(f"Total Function Execution time :{execution_time:.6f} second", )
        print("--------------------------------")
        return result
    return wrapper

# Main Function: Data Transformation
@my_decorators
def clean_data(*args, **kwargs):
    email, years_of_experince, salary = args

    # print("Email: ", email)
    # print("Experince: ", years_of_experince)
    # print("Salary:", salary)
    
    # 1 Extract email information
    email_part = email.split("@") # ['prakash.sherekar', 'globant.com']
    # print("email_part: ", email_part)
    first_name, last_name  = email_part[0].split(".",1)

    company = email_part[1].split(".")[0]

    # 2 Return transformed data
    return {
        "First_Name"    :   first_name.upper(),
        "Last_Name" :   last_name.upper(),
        "Company"   :   company.upper(),
        "Experince" :   years_of_experince,
        "Salary"    :  salary
    }


# Raw Data
raw_data = [
    ("prkash.shereakr@globant.com", 5, 1000),
    ("shital.ghadage@globant.com", 4, 900),
    ("Akash.Bhaltadk@globant.com",6, 1200),
    ("Sourabh.Patil@globant.com",6, 1200)

    ]

# appned only accept only one argument
# raw_data.append(
#     ("Shubham.Lagad@globant.com", 5, 800), # working fine 
#     ("Navin.Rai@globant.com",2, 100).      # when we pass two or more arguments then 'TypeError: list.append() takes exactly one argument (2 given)'
#     )


# 
raw_data.extend([
    ("Shubham.Lagad@globant.com", 5, 800),
    ("Navin.Rai@globant.com",2, 100)
    ]
)


print(raw_data)

# Process Records
processed_data=[]

for email, years_of_experince, salary in raw_data:
    result = clean_data(email, years_of_experince, salary)
    processed_data.append(result)


# Create Dataframe 
df = pd.DataFrame(processed_data)
df.index = range(1, len(df)+1)
df.index.name = "Employee_ID"

# print(df.index) # RangeIndex(start=1, stop=6, step=1, name='Employee_ID')
print("Employee Data\n")
print(df)
# Highest Salary
#method 1
# df_max_salary_1 = df["Salary"].max() # 1200 
# print("df_max_salary_1 :", df_max_salary_1)

# df_max_salary_2 = df["Salary"].idxmax()
# print("df_max_salary_2: ", df_max_salary_2)

# #method 3
# df_max_salary_3 = df.loc[df["Salary"].idxmax()]
# print("df_max_salary_2: \n",df_max_salary_3)

df_max_salary =  df[
    df["Salary"]==df["Salary"].max()
    ]

# Second Highest Salary 
second_highest = (
    df["Salary"]
    .drop_duplicates()
    .nlargest(2)
    .iloc[-1]
    )
# print(df["Salary"].nlargest(2).iloc[-1])
df_second_highest_salary = df[
    df["Salary"] == second_highest
    ]


# Low Salary 
df_lowest_salary_employee = df[
    df["Salary"] == df["Salary"].min()
    ]



df.to_csv("/Users/prakash.sherekar/Documents/pythonworkspace/output_files/globant_employee_data.csv", index=True)
print("Employee Records:", len(df))

df_max_salary.to_csv("/Users/prakash.sherekar/Documents/pythonworkspace/output_files/Higehst_Salary_Data.csv", index=True)
print("Highest Salary Records:", len(df_max_salary))

df_second_highest_salary.to_csv("/Users/prakash.sherekar/Documents/pythonworkspace/output_files/Second_Higehst_Salary_Data.csv", index=True)
print("Second Highest Salary Records:", len(df_second_highest_salary))

df_lowest_salary_employee.to_csv("/Users/prakash.sherekar/Documents/pythonworkspace/output_files/Lowest_Salary_Data.csv", index=True)
print("Lowest Salary Records:", len(df_lowest_salary_employee))



print("CSV created successfully")
