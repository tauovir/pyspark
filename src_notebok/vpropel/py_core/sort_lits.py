
### Sort list without sorting function
def sor_list(number_list : list) -> list:

    for i in range(len(number_list)):
        for j in (range(i+1, len(number_list))):
            if number_list[i] < number_list[j]:
                number_list[i],number_list[j] = number_list[j],number_list[i]
    print(number_list)

list1 = [2,3,16,7,20,77,50]
sor_list(number_list=list1)