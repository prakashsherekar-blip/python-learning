
def expoent_fun(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result = result * base_num
    return result

print(expoent_fun(2,3))



