

#------------------------------ Read File --------------------------------------
employee_file = open('/Users/prakash.sherekar/Documents/pythonworkspace/output_files/globant_employee_data.csv','r')

# print('\nemployee_file.readable')
# print(employee_file.readable()) #True or False

# print('\nemployee_file.read')
# print(employee_file.read()) # read all data from file 

# print('\nemployee_file.readline')
# print(employee_file.readline())
# print(employee_file.readline())


# print('\nemployee_file.readlines')
# print(employee_file.readlines()) # all rows stored in list 

# print(employee_file.readlines()[1]) # using index value get specific values 


# for employee in employee_file.readlines():
#     print(employee)
employee_file.close()


# ----------------------------------- Apped File ---------------------------

# employee_file_append = open('/Users/prakash.sherekar/Documents/pythonworkspace/output_files/globant_employee_data.csv','a')

# employee_file_append.write('\n7,Ram,RAI,GLOBANT,10,1100',)


# employee_file_append.close()


# ----------------------------------- Write  File ---------------------------

employee_file_write = open('/Users/prakash.sherekar/Documents/pythonworkspace/output_files/globant_employee_data_copy.csv','w')

employee_file_write.write('7,Ram,RAI,GLOBANT,10,1100',)

employee_file_write.close()




